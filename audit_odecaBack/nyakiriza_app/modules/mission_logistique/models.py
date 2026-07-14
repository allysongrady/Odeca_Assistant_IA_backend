from django.db import models
from nyakiriza_app.modules.logistique_vehicule.models import LogistiqueVehicule
from nyakiriza_app.modules.logistique_chauffeur.models import logistique_chauffeur


class MissionLogistique(models.Model):
    mission_logistique_id = models.AutoField(primary_key=True, db_column='mission_logistique_id')
    vehicule_id = models.ForeignKey(LogistiqueVehicule, on_delete=models.PROTECT, db_column='vehicule_id', related_name='missions')
    chauffeur_id = models.ForeignKey(logistique_chauffeur, on_delete=models.PROTECT, db_column='chauffeur_id', related_name='missions')
    kilometrage_depart = models.IntegerField(null=True, blank=True, db_column='kilometrage_depart')
    kilometrage_retour = models.IntegerField(null=True, blank=True, db_column='kilometrage_retour')
    distance_prevue_km = models.IntegerField(null=True, blank=True, db_column='distance_prevue_km')
    consommation_l100 = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, db_column='consommation_l100')
    litres_autorises = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True, db_column='litres_autorises')
    date_depart = models.DateTimeField(null=True, blank=True, db_column='date_depart')
    date_retour = models.DateTimeField(null=True, blank=True, db_column='date_retour')
    observation = models.TextField(null=True, blank=True, db_column='observation')
    created_at = models.DateTimeField(auto_now_add=True, db_column='created_at')

    class Meta:
        db_table = '"nyakiriza"."mission_logistique"'
        managed = False

    def __str__(self):
        return f"Mission {self.mission_logistique_id} - {self.vehicule_id.plaque} - {self.chauffeur_id.nom}"
