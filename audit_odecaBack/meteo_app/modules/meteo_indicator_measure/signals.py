"""
    Author: Generated
    description: Signals pour l'enregistrement automatique dans l'historique et évaluation des règles
    Date: 2026-02-15
"""
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import MeteoIndicatorMeasure
from meteo_app.modules.meteo_alert_history.models import MeteoAlertHistory
from .utils import get_alert_level, calculate_impact_severity
import logging

logger = logging.getLogger(__name__)


@receiver(post_save, sender=MeteoIndicatorMeasure)
def create_alert_history(sender, instance, created, **kwargs):
    """
    Crée automatiquement un enregistrement dans l'historique des alertes
    après la création ou modification d'une mesure
    """
    # Déterminer le niveau d'alerte
    alert_level = get_alert_level(instance)
    
    # Calculer la sévérité de l'impact
    impact_severity = calculate_impact_severity(instance)
    
    # Créer un commentaire automatique
    comment_parts = []
    
    if instance.rain1hmm:
        comment_parts.append(f"Pluie 1h: {instance.rain1hmm}mm")
    
    if instance.rain3hmm:
        comment_parts.append(f"Pluie 3h: {instance.rain3hmm}mm")
    
    if impact_severity['score'] > 0:
        comment_parts.append(f"Impact: {impact_severity['level']} (score: {impact_severity['score']})")
    
    if instance.householdsaffected:
        comment_parts.append(f"Ménages affectés: {instance.householdsaffected}")
    
    if instance.waterreacheshouses:
        comment_parts.append("Eau atteint les maisons")
    
    if instance.roadcut:
        comment_parts.append("Route coupée")
    
    if instance.meteocomment:
        comment_parts.append(f"Commentaire: {instance.meteocomment}")
    
    auto_comment = " | ".join(comment_parts) if comment_parts else "Mesure enregistrée"
    
    # Créer l'enregistrement dans l'historique
    MeteoAlertHistory.objects.create(
        indicator_measure_id=instance.id,
        province_id=instance.province_id,
        commune_id=instance.commune_id,
        zone_id=instance.zone_id,
        colline_id=instance.colline_id,
        level=alert_level,
        meteo_status_action_id=instance.meteo_status_action_id,
        indicator_type_source_id=instance.indicator_type_source_id,
        comment=auto_comment,
    )


@receiver(post_save, sender=MeteoIndicatorMeasure)
def update_previous_alert_history(sender, instance, created, **kwargs):
    """
    Met à jour l'historique précédent en définissant effective_to
    pour les alertes de la même localisation
    """
    if not created:  # Seulement lors de la mise à jour
        from django.utils import timezone
        
        # Fermer les alertes précédentes pour la même localisation
        MeteoAlertHistory.objects.filter(
            province_id=instance.province_id,
            commune_id=instance.commune_id,
            effective_to__isnull=True
        ).exclude(
            indicator_measure_id=instance.id
        ).update(
            effective_to=timezone.now()
        )



@receiver(post_save, sender=MeteoIndicatorMeasure)
def evaluate_rules_and_create_alerts(sender, instance, created, **kwargs):
    """
    Évalue automatiquement les règles météo et crée des alertes
    lorsqu'une mesure est créée OU modifiée
    """
    # Éviter les imports circulaires et les problèmes de signal
    import sys
    
    # Évaluer pour INSERT ET UPDATE
    try:
        # Import absolu pour éviter les problèmes
        from meteo_app.modules.meteo_rule.services import MeteoRuleEvaluationService
        
        action = "créée" if created else "mise à jour"
        print(f"🔔 [SIGNAL] Mesure #{instance.id} {action}")
        logger.info(f"🔔 Signal déclenché pour mesure #{instance.id} ({action})")
        
        # Évaluer la mesure contre toutes les règles actives
        result = MeteoRuleEvaluationService.evaluate_measure_against_rules(instance)
        
        print(f"📊 [SIGNAL] Résultat: {result}")
        logger.info(f"📊 Résultat évaluation: {result}")
        
        # Logger le résultat
        if result.get('status') == 'success' and result.get('alerts_created', 0) > 0:
            print(f"✅ [SIGNAL] {result['alerts_created']} alerte(s) créée(s)")
            logger.info(
                f"✅ Mesure #{instance.id} {action}: {result['alerts_created']} alerte(s) créée(s) "
                f"pour l'indicateur {instance.indicator_id}"
            )
        elif result.get('status') == 'no_rules':
            print(f"⚠️ [SIGNAL] Aucune règle active")
            logger.info(
                f"⚠️ Mesure #{instance.id} {action}: Aucune règle active pour l'indicateur {instance.indicator_id}"
            )
        else:
            print(f"ℹ️ [SIGNAL] Status={result.get('status')}")
            logger.info(f"ℹ️ Mesure #{instance.id} {action}: Status={result.get('status')}")
        
    except Exception as e:
        print(f"❌ [SIGNAL] Erreur: {str(e)}")
        import traceback
        traceback.print_exc()
        logger.error(
            f"❌ Erreur lors de l'évaluation des règles pour la mesure #{instance.id}: {str(e)}",
            exc_info=True
        )
