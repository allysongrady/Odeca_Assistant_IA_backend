import logging
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.utils import timezone
from ..starlink_abonnement_paiement.models import starlink_abonnement_paiement
from .models import StarlinkHistoriquePaiement

logger = logging.getLogger(__name__)


def _build_commentaire(instance, action):
    """Construit un commentaire automatique selon l'action."""
    statut = (
        instance.statut_validation_paiement_id.description
        if instance.statut_validation_paiement_id else 'N/A'
    )
    montant = instance.montant or 0
    kit = (
        instance.client_kit_abonnement_id.site
        if instance.client_kit_abonnement_id else 'N/A'
    )
    return (
        f"[{action}] Paiement #{instance.id} | "
        f"Montant: {montant} | Kit: {kit} | Statut: {statut}"
    )


@receiver(post_save, sender=starlink_abonnement_paiement)
def enregistrer_historique_paiement(sender, instance, created, **kwargs):
    """Enregistre automatiquement l'historique à chaque création/modification.
    
    Si l'instance porte _commentaire_action (posé par traiter_paiement),
    on l'utilise comme commentaire. Sinon on génère un commentaire automatique.
    """
    try:
        action = 'CREATION' if created else 'MODIFICATION'

        # Commentaire : priorité au commentaire manuel posé sur l'instance
        commentaire_custom = getattr(instance, '_commentaire_action', None)
        commentaire = commentaire_custom if commentaire_custom else _build_commentaire(instance, action)

        # User : priorité au user posé sur l'instance
        user = getattr(instance, '_user_action', instance.user_id)

        # date_validation = maintenant si statut = validé (id=1)
        date_validation = None
        if (
            instance.statut_validation_paiement_id
            and instance.statut_validation_paiement_id.id == 1
        ):
            date_validation = timezone.now()

        StarlinkHistoriquePaiement.objects.create(
            paiement_id=instance,
            user_id=user,
            commentaire=commentaire,
            date_validation=date_validation,
        )
        logger.info(f"Historique enregistré pour paiement #{instance.id} ({action})")
    except Exception as e:
        logger.error(f"Erreur historique paiement #{instance.id}: {str(e)}", exc_info=True)


@receiver(post_delete, sender=starlink_abonnement_paiement)
def enregistrer_suppression_paiement(sender, instance, **kwargs):
    """Enregistre automatiquement l'historique à chaque suppression."""
    try:
        StarlinkHistoriquePaiement.objects.create(
            paiement_id=None,
            user_id=instance.user_id,
            commentaire=_build_commentaire(instance, 'SUPPRESSION'),
            date_validation=None,
        )
        logger.info(f"Historique suppression enregistré pour paiement #{instance.id}")
    except Exception as e:
        logger.error(f"Erreur historique suppression #{instance.id}: {str(e)}", exc_info=True)
