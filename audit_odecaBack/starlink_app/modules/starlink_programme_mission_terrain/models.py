from django.db import models
from ..starlink_client.models import StarlinkClient
from gestionUtilisateur.modules.admin_user.models import admin_user_new
from ..starlink_survey_techniciens.models import starlink_survey_techniciens

class StarlinkProgrammeMissionTerrain(models.Model):
    TYPE_INTERVENTION_CHOICES = [
        ('INSTALLATION', 'Installation'),
        ('SURVEY', 'Survey'),
    ]
    
    id = models.BigAutoField(primary_key=True)
    client_id = models.ForeignKey(
        StarlinkClient,
        on_delete=models.RESTRICT,
        null=False,
        db_column='client_id',
        related_name='programmes_mission'
    )
    user_id = models.ForeignKey(
        admin_user_new,
        on_delete=models.DO_NOTHING,
        null=True,
        blank=True,
        db_column='user_id',
        related_name='programmes_mission'
    )
    date_declaration = models.DateTimeField(auto_now_add=True)
    date_intervention = models.DateTimeField(null=False)
    heure_intervention = models.TimeField(null=True, blank=True)
    type_intervention = models.CharField(
        max_length=20,
        choices=TYPE_INTERVENTION_CHOICES,
        null=False
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'starlink_programme_mission_terrain'
        managed = False
        # constraints = [
        #     models.CheckConstraint(
        #         check=models.Q(date_intervention__gte=models.F('date_declaration')),
        #         name='chk_date_intervention'
        #     ),
        #     models.CheckConstraint(
        #         check=models.Q(type_intervention__in=['INSTALLATION', 'SURVEY']),
        #         name='chk_type_intervention'
        #     ),
        # ]
    
    def __str__(self):
        return f"Programme {self.id} - {self.type_intervention} - Client {self.client_id}"


class StarlinkProgrammeMissionTerrainTechnicien(models.Model):
    # Pas de champ id auto, on utilise les deux champs comme identifiants
    programme_id = models.BigIntegerField(db_column='programme_id')
    technicien_id = models.BigIntegerField(db_column='technicien_id')  # Référence à admin_user.admin_id
    date_assignation = models.DateTimeField(null=True, blank=True, db_column='date_assignation')
    
    class Meta:
        db_table = 'starlink_programme_mission_terrain_technicien'
        managed = False
        unique_together = ('programme_id', 'technicien_id')
    
    def __str__(self):
        return f"Programme {self.programme_id} - Technicien {self.technicien_id}"
