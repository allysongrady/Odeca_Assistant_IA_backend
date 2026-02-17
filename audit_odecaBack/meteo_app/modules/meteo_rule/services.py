"""
Author: Generated
description: Service pour évaluer les règles météo et générer des alertes
Date: 2026-02-16
"""
from django.db import transaction
from django.utils import timezone
from .models import MeteoRule
from meteo_app.modules.meteo_alert.models import MeteoAlert


class MeteoRuleEvaluationService:
    """Service pour évaluer les règles et créer des alertes"""
    
    @staticmethod
    def evaluate_measure_against_rules(measure):
        """
        Évalue une mesure contre toutes les règles actives
        et crée des alertes si nécessaire
        
        Args:
            measure: Instance de MeteoIndicatorMeasure
            
        Returns:
            dict: Résumé des alertes créées
        """
        if not measure.indicator_id:
            return {'status': 'skipped', 'reason': 'Pas d\'indicateur défini'}
        
        # Récupérer les règles actives pour cet indicateur
        rules = MeteoRule.objects.filter(
            indicator_id=measure.indicator_id,
            active=True
        ).order_by('-weight')
        
        if not rules.exists():
            return {'status': 'no_rules', 'indicator_id': measure.indicator_id}
        
        alerts_created = []
        
        for rule in rules:
            alert_info = MeteoRuleEvaluationService._evaluate_single_rule(measure, rule)
            if alert_info:
                alerts_created.append(alert_info)
        
        return {
            'status': 'success',
            'measure_id': measure.id,
            'indicator_id': measure.indicator_id,
            'rules_evaluated': rules.count(),
            'alerts_created': len(alerts_created),
            'alerts': alerts_created
        }
    
    @staticmethod
    @transaction.atomic
    def _evaluate_single_rule(measure, rule):
        """
        Évalue une mesure contre une règle spécifique
        
        Args:
            measure: Instance de MeteoIndicatorMeasure
            rule: Instance de MeteoRule
            
        Returns:
            dict ou None: Informations sur l'alerte créée
        """
        # Déterminer la valeur à comparer selon l'indicateur
        value = MeteoRuleEvaluationService._get_measure_value(measure, rule)
        
        if value is None:
            return None
        
        # Vérifier les seuils
        alert_level = None
        threshold_value = None
        
        if rule.alert_threshold and value >= float(rule.alert_threshold):
            alert_level = 'ALERT'
            threshold_value = rule.alert_threshold
        elif rule.vigilance_threshold and value >= float(rule.vigilance_threshold):
            alert_level = 'VIGILANCE'
            threshold_value = rule.vigilance_threshold
        
        if not alert_level:
            return None
        
        # Vérifier si une alerte existe déjà pour cette mesure et cette règle
        existing_alert = MeteoAlert.objects.filter(
            meteo_indicator_measure_id=measure.id,
            code__contains=f"{rule.indicator.code if rule.indicator else 'UNKNOWN'}_{alert_level}"
        ).first()
        
        if existing_alert:
            # Alerte existe déjà, ne pas créer de doublon
            return {
                'alert_id': existing_alert.id,
                'alert_code': existing_alert.code,
                'alert_level': alert_level,
                'rule_id': rule.id,
                'value': value,
                'threshold': float(threshold_value),
                'already_exists': True
            }
        
        # Créer l'alerte
        indicator_code = rule.indicator.code if rule.indicator else 'UNKNOWN'
        alert_code = f"{indicator_code}_{alert_level}_{measure.id}_{int(timezone.now().timestamp())}"
        
        alert = MeteoAlert.objects.create(
            code=alert_code,
            label=f"{alert_level}: {indicator_code} - Seuil dépassé",
            description=f"Règle #{rule.id}: {rule.description or 'Pas de description'}. "
                       f"Valeur mesurée: {value}, Seuil: {threshold_value}. "
                       f"Mesure #{measure.id} du {measure.measured_at}",
            meteo_indicator_measure_id=measure.id,
            statut=0,  # Nouvelle alerte
            created_at=timezone.now()
        )
        
        return {
            'alert_id': alert.id,
            'alert_code': alert.code,
            'alert_level': alert_level,
            'rule_id': rule.id,
            'value': value,
            'threshold': float(threshold_value)
        }
    
    @staticmethod
    def _get_measure_value(measure, rule):
        """
        Extrait la valeur pertinente de la mesure selon l'indicateur
        
        Args:
            measure: Instance de MeteoIndicatorMeasure
            rule: Instance de MeteoRule
            
        Returns:
            float ou None: La valeur à comparer
        """
        if not rule.indicator:
            return None
        
        indicator_code = rule.indicator.code.upper()
        
        # Mapper les codes d'indicateurs aux champs de mesure
        field_mapping = {
            'RAIN': 'rain1hmm',
            'RAIN_1H': 'rain1hmm',
            'RAIN_3H': 'rain3hmm',
            'WATER_LEVEL': 'watermarkcm',
            'HOUSEHOLDS_AFFECTED': 'householdsaffected',
            'PEOPLE_DISPLACED': 'peopledisplaced',
            'INJURED': 'injured',
            'DEATHS': 'deaths',
        }
        
        field_name = field_mapping.get(indicator_code)
        
        if not field_name:
            # Essayer de trouver un champ correspondant
            field_name = indicator_code.lower()
        
        value = getattr(measure, field_name, None)
        
        if value is not None:
            try:
                return float(value)
            except (ValueError, TypeError):
                return None
        
        return None
    
    @staticmethod
    def get_active_rules_summary():
        """
        Retourne un résumé des règles actives groupées par indicateur
        
        Returns:
            list: Liste des règles groupées
        """
        rules = MeteoRule.objects.filter(active=True).select_related('indicator')
        
        summary = {}
        for rule in rules:
            indicator_id = rule.indicator_id or 0
            indicator_code = rule.indicator.code if rule.indicator else 'UNKNOWN'
            
            if indicator_id not in summary:
                summary[indicator_id] = {
                    'indicator_id': indicator_id,
                    'indicator_code': indicator_code,
                    'rules': []
                }
            
            summary[indicator_id]['rules'].append({
                'rule_id': rule.id,
                'description': rule.description,
                'vigilance_threshold': float(rule.vigilance_threshold) if rule.vigilance_threshold else None,
                'alert_threshold': float(rule.alert_threshold) if rule.alert_threshold else None,
                'weight': float(rule.weight)
            })
        
        return list(summary.values())
