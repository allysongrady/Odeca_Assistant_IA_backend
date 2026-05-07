from django.db import models
from starlink_app.modules.starlink_installation.models import starlink_installation


class historique_consommation(models.Model):
    id = models.AutoField(primary_key=True, db_column='id')
    date_debut=models.DateField(null=True, blank=True, db_column='date_debut')
    date_fin=models.DateField(null=True, blank=True, db_column='date_fin')
    acc=models.CharField(max_length=100, null=True, blank=True, db_column='acc')
    sl=models.CharField(max_length=100, null=True, blank=True, db_column='sl')
    content=models.JSONField(null=True, blank=True, db_column='content')
    date_creation=models.DateTimeField(auto_now_add=True, db_column='date_creation')
    
    class Meta:
        db_table = 'historique_consommation'
        ordering = ['-id']

    def __str__(self):
        return f"Historique Consommation - ACC: {self.acc}, SL: {self.sl}, Date Début: {self.date_debut}, Date Fin: {self.date_fin}"