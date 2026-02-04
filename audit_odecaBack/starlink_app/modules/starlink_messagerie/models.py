from django.db import models
from django.contrib.auth import get_user_model
from ..starlink_client_nature.models import StarlinkClientNature

User = get_user_model()

class StarlinkMessagerie(models.Model):
    STATUT_CHOICES = [
        ('brouillon', 'Brouillon'),
        ('programme', 'Programmé'),
        ('envoye', 'Envoyé'),
        ('echec', 'Échec'),
    ]
    
    PRIORITE_CHOICES = [
        ('basse', 'Basse'),
        ('normale', 'Normale'),
        ('haute', 'Haute'),
        ('urgente', 'Urgente'),
    ]
    
    id = models.BigAutoField(primary_key=True)
    objet = models.CharField(max_length=255)
    contenu = models.TextField()
    nature = models.CharField(max_length=50, null=True, blank=True)  # Champ libre sans contraintes
    path = models.CharField(max_length=255, null=True, blank=True)  # Chemin du template OU du fichier joint
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='brouillon')
    priorite = models.CharField(max_length=10, choices=PRIORITE_CHOICES, default='normale')
    nom_expediteur = models.CharField(max_length=255, null=True, blank=True)
    email_expediteur = models.CharField(max_length=255, null=True, blank=True)
    date_envoi = models.DateTimeField(null=True, blank=True)
    auteur = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, db_column='auteur_id', to_field='admin_id')
    
    class Meta:
        db_table = 'starlink_messagerie'
        indexes = [
            models.Index(fields=['date_envoi'], name='idx_msg_date_envoi'),
        ]
        app_label = 'starlink_app'
    
    def __str__(self):
        return self.objet


class StarlinkMessagerieCibles(models.Model):
    TYPE_CIBLE_CHOICES = [
        ('client', 'Client'),
        ('type_client', 'Type de Client'),
        ('abonnement', 'Abonnement'),
    ]
    
    STATUT_ENVOI_CHOICES = [
        ('non_envoye', 'Non envoyé'),
        ('envoye', 'Envoyé'),
        ('echec', 'Échec'),
        ('en_cours', 'En cours'),
    ]
    
    id = models.BigAutoField(primary_key=True)
    message = models.ForeignKey(StarlinkMessagerie, on_delete=models.CASCADE, db_column='message_id')
    type_cible = models.CharField(max_length=50, choices=TYPE_CIBLE_CHOICES)
    cible_id = models.BigIntegerField()  # ID du client, type_client, etc.
    statut_envoi = models.CharField(max_length=20, choices=STATUT_ENVOI_CHOICES, default='non_envoye')
    date_envoi = models.DateTimeField(null=True, blank=True)
    erreur = models.TextField(null=True, blank=True)  # Pour stocker les erreurs d'envoi
    nature_client = models.ForeignKey(StarlinkClientNature, on_delete=models.SET_NULL, null=True, blank=True, db_column='nature_client_id')  # Nature du client ciblé
    
    class Meta:
        db_table = 'starlink_messagerie_cibles'
        indexes = [
            models.Index(fields=['message_id'], name='idx_msg_cibles_message'),
        ]
        app_label = 'starlink_app'
    
    def __str__(self):
        return f"{self.message.objet} - {self.type_cible} {self.cible_id}"