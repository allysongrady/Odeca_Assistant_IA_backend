"""
Modèle pour l'historique des paiements Starlink.
Enregistre toutes les modifications apportées aux paiements.
"""
from django.db import models
from django.conf import settings
from ..starlink_abonnement_paiement.models import starlink_abonnement_paiement


class StarlinkHistoriquePaiement(models.Model):
    """
    Historique des modifications de paiements.
    Enregistre automatiquement chaque création, modification ou suppression.
    """
    ACTION_CHOICES = [
        ('CREATE', 'Création'),
        ('UPDATE', 'Modification'),
        ('DELETE', 'Suppression'),
        ('VALIDATE', 'Validation'),
        ('REJECT', 'Rejet'),
    ]

    id = models.AutoField(primary_key=True)
    date_action = models.DateTimeField(
        auto_now_add=True,
        help_text="Date et heure de l'action"
    )

    # Référence au paiement (peut être null si supprimé)
    paiement_id = models.ForeignKey(
        starlink_abonnement_paiement,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        db_column='paiement_id',
        related_name='historiques'
    )

    # Type d'action effectuée
    action = models.CharField(
        max_length=20,
        choices=ACTION_CHOICES,
        help_text="Type d'action effectuée"
    )

    # Utilisateur qui a effectué l'action
    user_id = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        db_column='user_id',
        related_name='historiques_paiement'
    )

    # Données avant modification (JSON)
    donnees_avant = models.JSONField(
        blank=True,
        null=True,
        help_text="État du paiement avant modification"
    )

    # Données après modification (JSON)
    donnees_apres = models.JSONField(
        blank=True,
        null=True,
        help_text="État du paiement après modification"
    )

    # Commentaire sur l'action
    commentaire_action = models.TextField(
        blank=True,
        null=True,
        help_text="Commentaire ou raison de l'action"
    )

    # Informations supplémentaires
    montant_avant = models.FloatField(
        blank=True,
        null=True,
        help_text="Montant avant modification"
    )
    montant_apres = models.FloatField(
        blank=True,
        null=True,
        help_text="Montant après modification"
    )

    statut_avant = models.IntegerField(
        blank=True,
        null=True,
        help_text="ID du statut avant modification"
    )
    statut_apres = models.IntegerField(
        blank=True,
        null=True,
        help_text="ID du statut après modification"
    )

    # Numéro de facture associé (pour faciliter les recherches)
    num_facture = models.CharField(
        max_length=50,
        blank=True,
        null=True,
        help_text="Numéro de facture associé au paiement"
    )

    class Meta:
        db_table = 'starlink_historique_paiement'
        ordering = ['-date_action']
        verbose_name = 'Historique de paiement'
        verbose_name_plural = 'Historiques de paiements'
        indexes = [
            models.Index(fields=['-date_action']),
            models.Index(fields=['paiement_id']),
            models.Index(fields=['user_id']),
            models.Index(fields=['action']),
        ]

    def __str__(self):
        action_display = self.get_action_display()
        if self.paiement_id:
            return (
                f"{action_display} - Paiement #{self.paiement_id.id} "
                f"le {self.date_action.strftime('%d/%m/%Y %H:%M')}"
            )
        return (
            f"{action_display} le "
            f"{self.date_action.strftime('%d/%m/%Y %H:%M')}"
        )

    def get_modifications(self):
        """
        Retourne un dictionnaire des champs modifiés.
        """
        if not self.donnees_avant or not self.donnees_apres:
            return {}

        modifications = {}
        for key in self.donnees_apres.keys():
            valeur_avant = self.donnees_avant.get(key)
            valeur_apres = self.donnees_apres.get(key)
            if valeur_avant != valeur_apres:
                modifications[key] = {
                    'avant': valeur_avant,
                    'apres': valeur_apres
                }
        return modifications
