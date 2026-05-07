"""
Signaux pour enregistrer automatiquement l'historique des paiements.
"""
import logging
from django.db.models.signals import post_save, post_delete, pre_save
from django.dispatch import receiver
from ..starlink_abonnement_paiement.models import starlink_abonnement_paiement
from ..starlink_facture.models import starlink_facture
from .models import StarlinkHistoriquePaiement

logger = logging.getLogger(__name__)


def get_num_facture_from_paiement(paiement):
    """
    Récupère le numéro de facture associé au paiement.
    Cherche via client_id, echeance_id et abonnement_id.
    """
    try:
        logger.info(
            f"Recherche facture pour paiement {paiement.id}: "
            f"client_id={paiement.client_id.id if paiement.client_id else None}, "
            f"echeance_id={paiement.echeance_id.id if paiement.echeance_id else None}, "
            f"abonnement_id={paiement.client_kit_abonnement_id.id if paiement.client_kit_abonnement_id else None}"
        )

        # Chercher la facture correspondante
        facture = starlink_facture.objects.filter(
            client_id=paiement.client_id,
            echeance_id=paiement.echeance_id,
            abonnement_id=paiement.client_kit_abonnement_id
        ).first()

        if facture:
            logger.info(
                f"Facture trouvée: id={facture.id}, "
                f"num_facture={facture.num_facture}"
            )
            if facture.num_facture:
                return facture.num_facture
            else:
                logger.warning(
                    f"Facture {facture.id} trouvée mais num_facture est vide"
                )
        else:
            logger.warning(
                f"Aucune facture trouvée pour paiement {paiement.id}"
            )
        return None
    except Exception as e:
        logger.error(
            f"Erreur lors de la récupération du num_facture: {str(e)}",
            exc_info=True
        )
        return None


def get_paiement_data(paiement):
    """Convertit un objet paiement en dictionnaire."""
    data = {
        'id': paiement.id,
        'client_id': paiement.client_id.id if paiement.client_id else None,
        'code_client': paiement.code_client,
        'montant': paiement.montant,
        'commentaire': paiement.commentaire,
        'user_id': paiement.user_id.id if paiement.user_id else None,
        'client_kit_abonnement_id': (
            paiement.client_kit_abonnement_id.id
            if paiement.client_kit_abonnement_id else None
        ),
        'echeance_id': (
            paiement.echeance_id.id if paiement.echeance_id else None
        ),
        'statut_validation_paiement_id': (
            paiement.statut_validation_paiement_id.id
            if paiement.statut_validation_paiement_id else None
        ),
        'source': paiement.source,
        'path': str(paiement.path) if paiement.path else None,
        'date_insertion': (
            paiement.date_insertion.isoformat()
            if paiement.date_insertion else None
        ),
        'num_facture': get_num_facture_from_paiement(paiement),
    }

    return data


# Variable globale pour stocker l'état avant modification
_paiement_avant_modification = {}


@receiver(pre_save, sender=starlink_abonnement_paiement)
def capture_paiement_avant_modification(sender, instance, **kwargs):
    """Capture l'état du paiement avant modification."""
    if instance.pk:
        try:
            ancien = starlink_abonnement_paiement.objects.get(pk=instance.pk)
            _paiement_avant_modification[instance.pk] = get_paiement_data(
                ancien
            )
        except starlink_abonnement_paiement.DoesNotExist:
            pass


@receiver(post_save, sender=starlink_abonnement_paiement)
def enregistrer_historique_paiement(sender, instance, created, **kwargs):
    """Enregistre l'historique lors de la création ou modification."""
    try:
        logger.info(
            f"Signal post_save déclenché pour paiement {instance.id}, "
            f"created={created}"
        )

        donnees_apres = get_paiement_data(instance)

        if created:
            # Création d'un nouveau paiement
            historique = StarlinkHistoriquePaiement.objects.create(
                paiement_id=instance,
                action='CREATE',
                donnees_apres=donnees_apres,
                montant_apres=instance.montant,
                statut_apres=(
                    instance.statut_validation_paiement_id.id
                    if instance.statut_validation_paiement_id else None
                ),
                user_id=instance.user_id,
            )
            logger.info(f"Historique créé avec succès: {historique.id}")
        else:
            # Modification d'un paiement existant
            donnees_avant = _paiement_avant_modification.get(instance.pk, {})

            # Déterminer le type d'action
            action = 'UPDATE'
            if donnees_avant and donnees_apres:
                statut_avant_id = donnees_avant.get(
                    'statut_validation_paiement_id'
                )
                statut_apres_id = donnees_apres.get(
                    'statut_validation_paiement_id'
                )

                if statut_avant_id != statut_apres_id:
                    if statut_apres_id == 1:
                        action = 'VALIDATE'
                    elif statut_apres_id == 3:
                        action = 'REJECT'

            historique = StarlinkHistoriquePaiement.objects.create(
                paiement_id=instance,
                action=action,
                donnees_avant=donnees_avant,
                donnees_apres=donnees_apres,
                montant_avant=donnees_avant.get('montant'),
                montant_apres=instance.montant,
                statut_avant=donnees_avant.get(
                    'statut_validation_paiement_id'
                ),
                statut_apres=(
                    instance.statut_validation_paiement_id.id
                    if instance.statut_validation_paiement_id else None
                ),
                user_id=instance.user_id,
            )
            logger.info(
                f"Historique mis à jour avec succès: {historique.id}, "
                f"action={action}"
            )

            # Nettoyer le cache
            if instance.pk in _paiement_avant_modification:
                del _paiement_avant_modification[instance.pk]
    except Exception as e:
        logger.error(
            f"Erreur lors de l'enregistrement de l'historique: {str(e)}",
            exc_info=True
        )


@receiver(post_delete, sender=starlink_abonnement_paiement)
def enregistrer_suppression_paiement(sender, instance, **kwargs):
    """Enregistre l'historique lors de la suppression."""
    donnees_avant = get_paiement_data(instance)

    StarlinkHistoriquePaiement.objects.create(
        paiement_id=None,
        action='DELETE',
        donnees_avant=donnees_avant,
        montant_avant=instance.montant,
        statut_avant=(
            instance.statut_validation_paiement_id.id
            if instance.statut_validation_paiement_id else None
        ),
        user_id=instance.user_id,
        commentaire_action=f"Paiement #{instance.id} supprimé",
    )
