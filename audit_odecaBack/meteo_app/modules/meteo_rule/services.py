"""
Author: Generated
description: Service pour évaluer les règles météo et générer des alertes
Date: 2026-02-16
"""
from django.db import transaction
from django.utils import timezone
from .models import MeteoRule
from meteo_app.modules.meteo_alert.models import MeteoAlert
import logging

logger = logging.getLogger(__name__)


class MeteoRuleEvaluationService:
    """Service pour évaluer les règles et créer des alertes"""
    
    @staticmethod
    def evaluate_measure_against_rules(measure):
        """
        Évalue une mesure contre toutes les règles actives ET les règles combinées
        et crée des alertes si nécessaire
        
        Args:
            measure: Instance de MeteoIndicatorMeasure
            
        Returns:
            dict: Résumé des alertes créées
        """
        alerts_created = []
        
        # 1. Évaluer les règles combinées (prioritaires)
        combined_alerts = MeteoRuleEvaluationService._evaluate_combined_rules(measure)
        alerts_created.extend(combined_alerts)
        
        # 2. Si pas d'alerte combinée, évaluer les règles simples de la table meteo_rule
        if not combined_alerts and measure.indicator_id:
            rules = MeteoRule.objects.filter(
                indicator_id=measure.indicator_id,
                active=True
            ).order_by('-weight')
            
            for rule in rules:
                alert_info = MeteoRuleEvaluationService._evaluate_single_rule(measure, rule)
                if alert_info:
                    alerts_created.append(alert_info)
        
        return {
            'status': 'success',
            'measure_id': measure.id,
            'indicator_id': measure.indicator_id,
            'alerts_created': len(alerts_created),
            'alerts': alerts_created
        }
    
    @staticmethod
    @transaction.atomic
    def _evaluate_combined_rules(measure):
        """
        Évalue les règles combinées complexes
        
        Règles:
        1. SI (pluie1h ≥ 35 mm OU pluie3h ≥ 70 mm) ET (montée rivière ≥ 40 cm/30min) → ALERTE
        2. SI (pluie1h ≥ 20 mm OU pluie3h ≥ 40 mm OU rivière ≥ 20 cm) → VIGILANCE
        3. SI (waterreacheshouses = true) OU (ménages affectés ≥ 20) → ALERTE
        
        Args:
            measure: Instance de MeteoIndicatorMeasure
            
        Returns:
            list: Liste des alertes créées
        """
        alerts = []
        
        # Extraire les valeurs
        rain1h = float(measure.rain1hmm or 0)
        rain3h = float(measure.rain3hmm or 0)
        watermark = int(measure.watermarkcm or 0)
        households = int(measure.householdsaffected or 0)
        water_reaches_houses = measure.waterreacheshouses or False
        riverrise = measure.riverrise30m  # "yes" ou autre valeur
        
        # Convertir riverrise30m en cm si possible
        riverrise_cm = 0
        if riverrise and isinstance(riverrise, str):
            if riverrise.lower() in ['yes', 'oui', 'true']:
                riverrise_cm = 40  # Considérer comme dépassement si "yes"
        
        # RÈGLE 1: ALERTE COMBINÉE PLUIE + RIVIÈRE
        # (pluie1h ≥ 35 OU pluie3h ≥ 70) ET (montée rivière ≥ 40 cm/30min)
        if (rain1h >= 35 or rain3h >= 70) and riverrise_cm >= 40:
            alert = MeteoRuleEvaluationService._create_alert(
                measure=measure,
                alert_type='ALERTE',
                code_suffix='PLUIE_RIVIERE',
                label='ALERTE: Pluie intense + Montée rapide de la rivière',
                description=f'Pluie 1h: {rain1h}mm, Pluie 3h: {rain3h}mm, Montée rivière: {riverrise_cm}cm/30min. '
                           f'Risque d\'inondation majeure.',
                statut=0
            )
            if alert:
                alerts.append(alert)
                logger.info(f"Mesure #{measure.id}: ALERTE PLUIE+RIVIÈRE créée")
        
        # RÈGLE 3: ALERTE IMPACT HUMAIN
        # (waterreacheshouses = true) OU (ménages affectés ≥ 20)
        elif water_reaches_houses or households >= 20:
            alert = MeteoRuleEvaluationService._create_alert(
                measure=measure,
                alert_type='ALERTE',
                code_suffix='IMPACT_HUMAIN',
                label='ALERTE: Impact sur les populations',
                description=f'Eau atteint les maisons: {water_reaches_houses}, '
                           f'Ménages affectés: {households}. Action immédiate requise.',
                statut=0
            )
            if alert:
                alerts.append(alert)
                logger.info(f"Mesure #{measure.id}: ALERTE IMPACT HUMAIN créée")
        
        # RÈGLE 2: VIGILANCE
        # (pluie1h ≥ 20 OU pluie3h ≥ 40 OU rivière ≥ 20 cm)
        elif rain1h >= 20 or rain3h >= 40 or watermark >= 20:
            alert = MeteoRuleEvaluationService._create_alert(
                measure=measure,
                alert_type='VIGILANCE',
                code_suffix='METEO',
                label='VIGILANCE: Conditions météorologiques à surveiller',
                description=f'Pluie 1h: {rain1h}mm, Pluie 3h: {rain3h}mm, '
                           f'Niveau d\'eau: {watermark}cm. Surveillance renforcée.',
                statut=0
            )
            if alert:
                alerts.append(alert)
                logger.info(f"Mesure #{measure.id}: VIGILANCE créée")
        
        return alerts
    
    @staticmethod
    @transaction.atomic
    def _create_alert(measure, alert_type, code_suffix, label, description, statut=0):
        """
        Crée une alerte dans meteo_alert
        
        Args:
            measure: Instance de MeteoIndicatorMeasure
            alert_type: Type d'alerte (ALERTE, VIGILANCE, etc.)
            code_suffix: Suffixe pour le code unique
            label: Libellé de l'alerte
            description: Description détaillée
            statut: Statut initial (0: en attente)
            
        Returns:
            dict ou None: Informations sur l'alerte créée
        """
        # Générer un code unique
        timestamp = int(timezone.now().timestamp())
        alert_code = f"{alert_type}_{code_suffix}_{measure.id}_{timestamp}"
        
        # Vérifier si une alerte similaire existe déjà (même mesure, même type)
        existing = MeteoAlert.objects.filter(
            meteo_indicator_measure_id=measure.id,
            type=alert_type
        ).first()
        
        if existing:
            logger.debug(f"Alerte {alert_type} existe déjà pour mesure #{measure.id}")
            return {
                'alert_id': existing.id,
                'alert_code': existing.code,
                'alert_type': alert_type,
                'already_exists': True
            }
        
        # Créer l'alerte
        try:
            alert = MeteoAlert.objects.create(
                code=alert_code,
                label=label,
                description=description,
                type=alert_type,
                meteo_indicator_measure_id=measure.id,
                statut=statut,
                created_at=timezone.now()
            )
            
            # Mettre à jour la mesure avec la règle qui a déclenché l'alerte
            if not measure.meteo_rule_id:
                # Chercher une règle correspondante si elle existe
                rule = MeteoRule.objects.filter(
                    indicator_id=measure.indicator_id,
                    active=True
                ).first()
                if rule:
                    measure.meteo_rule_id = rule.id
                    measure.save(update_fields=['meteo_rule_id'])
            
            return {
                'alert_id': alert.id,
                'alert_code': alert.code,
                'alert_type': alert_type,
                'label': label,
                'statut': statut,
                'created': True
            }
        except Exception as e:
            logger.error(f"Erreur création alerte pour mesure #{measure.id}: {str(e)}")
            return None
    
    @staticmethod
    @transaction.atomic
    def _evaluate_single_rule(measure, rule):
        """
        Évalue une mesure contre une règle spécifique de la table meteo_rule
        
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
            alert_level = 'ALERTE'
            threshold_value = rule.alert_threshold
        elif rule.vigilance_threshold and value >= float(rule.vigilance_threshold):
            alert_level = 'VIGILANCE'
            threshold_value = rule.vigilance_threshold
        
        if not alert_level:
            return None
        
        # Créer l'alerte via la méthode centralisée
        indicator_code = rule.indicator.code if rule.indicator else 'UNKNOWN'
        
        return MeteoRuleEvaluationService._create_alert(
            measure=measure,
            alert_type=alert_level,
            code_suffix=f"{indicator_code}_RULE{rule.id}",
            label=f"{alert_level}: {indicator_code} - Seuil dépassé",
            description=f"Règle #{rule.id}: {rule.description or 'Pas de description'}. "
                       f"Valeur mesurée: {value}, Seuil: {threshold_value}. "
                       f"Mesure #{measure.id} du {measure.measured_at}",
            statut=0
        )
    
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
