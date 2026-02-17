"""
    Author: Generated
    description: Services pour la gestion des mesures météo et leurs dépendances
    Date: 2026-02-15
"""
from django.utils import timezone
from django.db import transaction
from .models import MeteoIndicatorMeasure
from meteo_app.modules.meteo_alert_history.models import MeteoAlertHistory
from .rule_models import MeteoRuleResult


class MeteoMeasureService:
    """Service pour gérer les mesures météo et leurs dépendances"""
    
    @staticmethod
    def evaluate_rules_for_measure(measure):
        
        try:
            from meteo_app.modules.meteo_rule.models import MeteoRule
            from meteo_app.modules.meteo_alert.models import MeteoAlert
            from .rule_models import MeteoRuleResult
            import logging
            
            logger = logging.getLogger(__name__)
            
            if not measure.indicator_id:
                logger.info(f"Mesure {measure.id}: pas d'indicateur défini, évaluation ignorée")
                return {'status': 'skipped', 'reason': 'Pas d\'indicateur défini'}
            
            # Récupérer les règles actives pour cet indicateur
            rules = MeteoRule.objects.filter(
                indicator_id=measure.indicator_id,
                active=True
            ).select_related('indicator').order_by('-weight')
            
            if not rules.exists():
                logger.info(f"Mesure {measure.id}: aucune règle active pour l'indicateur {measure.indicator_id}")
                return {'status': 'no_rules', 'indicator_id': measure.indicator_id}
            
            rules_triggered = 0
            alerts_created = 0
            
            for rule in rules:
                # Déterminer la valeur à comparer selon l'indicateur
                value = MeteoMeasureService._get_measure_value(measure, rule)
                
                if value is None:
                    continue
                
                # Vérifier les seuils
                alert_level = None
                threshold_value = None
                
                if rule.alert_threshold and value >= float(rule.alert_threshold):
                    alert_level = 'ALERT'
                    threshold_value = rule.alert_threshold
                elif rule.vigilance_threshold and value >= float(rule.vigilance_threshold):
                    alert_level = 'VIGILANCE'
                    threshold_value = rule.vigilance_threshold
                
                # Si un seuil est dépassé
                if alert_level:
                    # 1. Créer l'entrée dans meteo_rule_result
                    MeteoRuleResult.objects.create(
                        rule_id=rule.id,
                        indicator_measure_id=measure.id,
                        created_at=timezone.now()
                    )
                    rules_triggered += 1
                    
                    # 2. Créer l'alerte dans meteo_alert
                    indicator_code = rule.indicator.code if rule.indicator else 'UNKNOWN'
                    alert_code = f"{indicator_code}_{alert_level}_{measure.id}_{int(timezone.now().timestamp())}"
                    
                    MeteoAlert.objects.create(
                        code=alert_code,
                        label=f"{alert_level}: {indicator_code} - Seuil dépassé",
                        description=f"Règle #{rule.id}: {rule.description or 'Pas de description'}. "
                                   f"Valeur mesurée: {value}, Seuil: {threshold_value}. "
                                   f"Mesure #{measure.id} du {measure.measured_at}",
                        meteo_indicator_measure_id=measure.id,
                        statut=0,  # Nouvelle alerte
                        created_at=timezone.now()
                    )
                    alerts_created += 1
                    
                    logger.info(f"Alerte créée: {alert_code} pour mesure {measure.id}")
            
            logger.info(f"Mesure {measure.id}: {rules_triggered} règles déclenchées, {alerts_created} alertes créées")
            
            return {
                'status': 'success',
                'measure_id': measure.id,
                'indicator_id': measure.indicator_id,
                'rules_evaluated': rules.count(),
                'rules_triggered': rules_triggered,
                'alerts_created': alerts_created
            }
            
        except Exception as e:
            import logging
            logger = logging.getLogger(__name__)
            logger.error(f"Erreur lors de l'évaluation des règles pour la mesure {measure.id}: {str(e)}")
            return {'status': 'error', 'message': str(e)}
    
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
        
        code_raw = (rule.indicator.code or "").strip()
        indicator_code = code_raw.upper().replace(" ", "_")
        
        # Mapper les codes d'indicateurs aux champs de mesure
        field_mapping = {
            'RAIN': 'rain1hmm',
            'RAIN_1H': 'rain1hmm',
            'RAIN_3H': 'rain3hmm',
            'PLUIE': 'rain1hmm',
            'PLUIE_1H': 'rain1hmm',
            'PLUIE_3H': 'rain3hmm',
            'WATER_LEVEL': 'watermarkcm',
            'WATERMARKCM': 'watermarkcm',
            'HOUSEHOLDS_AFFECTED': 'householdsaffected',
            'PEOPLE_DISPLACED': 'peopledisplaced',
            'INJURED': 'injured',
            'DEATHS': 'deaths',
        }
        
        field_name = field_mapping.get(indicator_code)
        
        if not field_name:
            # Fallback: codes contenant 1H/3H/RAIN/PLUIE
            if '3H' in indicator_code or '3_H' in indicator_code:
                field_name = 'rain3hmm'
            elif '1H' in indicator_code or '1_H' in indicator_code or 'RAIN' in indicator_code or 'PLUIE' in indicator_code:
                field_name = 'rain1hmm'
            else:
                field_name = indicator_code.lower().replace(" ", "_")
        
        value = getattr(measure, field_name, None)
        
        if value is not None:
            try:
                return float(value)
            except (ValueError, TypeError):
                return None
        
        return None
    
    @staticmethod
    def determine_alert_level(measure):
        """
        Détermine le niveau d'alerte basé sur les données de la mesure
        """
        # Logique pour déterminer le niveau d'alerte
        # Exemple basé sur les précipitations et impacts
        
        if measure.deaths and measure.deaths > 0:
            return 'CRITICAL'
        
        if measure.injured and measure.injured > 0:
            return 'HIGH'
        
        if measure.peopledisplaced and measure.peopledisplaced > 10:
            return 'HIGH'
        
        if measure.householdsaffected and measure.householdsaffected > 50:
            return 'MEDIUM'
        
        if measure.rain1hmm and measure.rain1hmm > 50:
            return 'MEDIUM'
        
        if measure.rain3hmm and measure.rain3hmm > 100:
            return 'MEDIUM'
        
        if measure.waterreacheshouses or measure.roadcut:
            return 'MEDIUM'
        
        if measure.rain1hmm and measure.rain1hmm > 20:
            return 'LOW'
        
        return 'INFO'
    
    @staticmethod
    @transaction.atomic
    def create_alert_history(measure, alert_id=None, comment=None, admin_id=None):
        """
        Crée une entrée dans l'historique des alertes pour une mesure
        """
        level = MeteoMeasureService.determine_alert_level(measure)
        
        alert_history = MeteoAlertHistory.objects.create(
            indicator_measure_id=measure.id,
            province_id=measure.province_id,
            commune_id=measure.commune_id,
            zone_id=measure.zone_id,
            colline_id=measure.colline_id,
            admin_id=admin_id or measure.admin_id,
            alert_id=alert_id,
            level=level,
            meteo_status_action_id=measure.meteo_status_action_id,
            indicator_type_source_id=measure.indicator_type_source_id,
            comment=comment,
            effective_from=timezone.now()
        )
        
        return alert_history
    
    @staticmethod
    @transaction.atomic
    def update_measure_with_dependencies(measure_id, update_data, user_id=None):
        """
        Met à jour une mesure et gère les dépendances (historique et règles)
        """
        try:
            measure = MeteoIndicatorMeasure.objects.get(id=measure_id)
            
            # Sauvegarder l'ancien niveau d'alerte
            old_level = MeteoMeasureService.determine_alert_level(measure)
            
            # Mettre à jour la mesure
            for key, value in update_data.items():
                if hasattr(measure, key):
                    setattr(measure, key, value)
            
            measure.save()
            
            # Déterminer le nouveau niveau d'alerte
            new_level = MeteoMeasureService.determine_alert_level(measure)
            
            # Si le niveau d'alerte a changé, créer une entrée dans l'historique
            if old_level != new_level:
                comment = f"Niveau d'alerte changé de {old_level} à {new_level} suite à une mise à jour"
                MeteoMeasureService.create_alert_history(
                    measure=measure,
                    comment=comment,
                    admin_id=user_id
                )
            
            # Réévaluer les règles pour cette mesure
            MeteoMeasureService.evaluate_rules_for_measure(measure)
            
            return measure, True, "Mesure mise à jour avec succès"
            
        except MeteoIndicatorMeasure.DoesNotExist:
            return None, False, "Mesure non trouvée"
        except Exception as e:
            return None, False, f"Erreur lors de la mise à jour: {str(e)}"
    
    @staticmethod
    @transaction.atomic
    def close_alert_history(measure_id, admin_id=None, comment=None):
        """
        Ferme les alertes actives pour une mesure
        """
        active_alerts = MeteoAlertHistory.objects.filter(
            indicator_measure_id=measure_id,
            effective_to__isnull=True
        )
        
        closed_count = 0
        for alert in active_alerts:
            alert.effective_to = timezone.now()
            if comment:
                alert.comment = f"{alert.comment or ''}\n{comment}".strip()
            alert.save()
            closed_count += 1
        
        return closed_count
    
    @staticmethod
    def get_measure_with_history(measure_id):
        """
        Récupère une mesure avec son historique d'alertes
        """
        try:
            measure = MeteoIndicatorMeasure.objects.get(id=measure_id)
            history = MeteoAlertHistory.objects.filter(
                indicator_measure_id=measure_id
            ).order_by('-created_at')
            
            return {
                'measure': measure,
                'alert_history': history,
                'current_level': MeteoMeasureService.determine_alert_level(measure)
            }
        except MeteoIndicatorMeasure.DoesNotExist:
            return None
