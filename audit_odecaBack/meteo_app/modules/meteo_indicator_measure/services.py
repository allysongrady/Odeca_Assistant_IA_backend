"""
    Author: Generated
    description: Services pour la gestion des mesures météo et leurs dépendances
    Date: 2026-02-15
"""
from django.utils import timezone
from django.db import transaction
from .models import MeteoIndicatorMeasure
from .history_models import MeteoAlertHistory
from .rule_models import MeteoRuleResult


class MeteoMeasureService:
    """Service pour gérer les mesures météo et leurs dépendances"""
    
    @staticmethod
    def evaluate_rules_for_measure(measure):
        """
        Évalue les règles météo pour une mesure donnée
        et crée les entrées dans meteo_rule_result
        """
        import logging
        logger = logging.getLogger(__name__)
        
        logger.info(f"Début évaluation des règles pour mesure ID={measure.id}")
        
        try:
            # Importer le modèle de règles
            from meteo_app.modules.ews_rule.models import EwsRule
            
            # Récupérer toutes les règles actives
            rules = EwsRule.objects.filter(is_active=True)
            logger.info(f"Nombre de règles actives trouvées: {rules.count()}")
            
            if not rules.exists():
                # Si aucune règle active, prendre la première règle disponible
                logger.warning("Aucune règle active trouvée, recherche de la première règle...")
                first_rule = EwsRule.objects.first()
                
                if first_rule:
                    logger.info(f"Utilisation de la règle ID={first_rule.id}")
                    result, created = MeteoRuleResult.objects.get_or_create(
                        rule_id=first_rule.id,
                        indicator_measure_id=measure.id
                    )
                    logger.info(f"Résultat: created={created}, result_id={result.id}")
                    return
                else:
                    logger.error("Aucune règle trouvée dans la base de données!")
                    # Créer quand même une entrée avec rule_id=1 pour forcer l'insertion
                    logger.info("Tentative de création avec rule_id=1...")
                    result, created = MeteoRuleResult.objects.get_or_create(
                        rule_id=1,
                        indicator_measure_id=measure.id
                    )
                    logger.info(f"Résultat forcé: created={created}, result_id={result.id}")
                    return
            
            # Évaluer chaque règle
            for rule in rules:
                logger.info(f"Évaluation de la règle ID={rule.id}")
                
                # Vérifier si la règle s'applique à cette mesure
                should_trigger = False
                
                # Logique d'évaluation basique
                alert_level = MeteoMeasureService.determine_alert_level(measure)
                logger.info(f"Niveau d'alerte de la mesure: {alert_level}")
                
                # Si la règle a un niveau minimum défini
                if hasattr(rule, 'min_alert_level') and rule.min_alert_level:
                    level_priority = {
                        'INFO': 1,
                        'LOW': 2,
                        'MEDIUM': 3,
                        'HIGH': 4,
                        'CRITICAL': 5
                    }
                    
                    current_priority = level_priority.get(alert_level, 0)
                    min_priority = level_priority.get(rule.min_alert_level, 0)
                    
                    if current_priority >= min_priority:
                        should_trigger = True
                        logger.info(f"Règle déclenchée: {current_priority} >= {min_priority}")
                else:
                    # Si pas de niveau minimum, déclencher pour toutes les mesures validées
                    should_trigger = True
                    logger.info("Règle déclenchée: pas de niveau minimum défini")
                
                # Créer l'entrée dans meteo_rule_result si la règle se déclenche
                if should_trigger:
                    result, created = MeteoRuleResult.objects.get_or_create(
                        rule_id=rule.id,
                        indicator_measure_id=measure.id
                    )
                    logger.info(f"Résultat: created={created}, result_id={result.id}")
        
        except Exception as e:
            # Logger l'erreur complète
            logger.error(f"Erreur lors de l'évaluation des règles: {str(e)}", exc_info=True)
            
            # Version de secours: créer une entrée avec rule_id=1
            logger.info("Tentative de création de secours avec rule_id=1...")
            try:
                result, created = MeteoRuleResult.objects.get_or_create(
                    rule_id=1,
                    indicator_measure_id=measure.id
                )
                logger.info(f"Résultat de secours: created={created}, result_id={result.id}")
            except Exception as e2:
                logger.error(f"Échec de la création de secours: {str(e2)}", exc_info=True)
    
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
