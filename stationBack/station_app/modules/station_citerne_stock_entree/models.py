from django.db import models
from gestionUtilisateur.models import admin_user
from station_app.modules.station_citerne.models import station_citerne
from station_app.modules.station_fournisseur.models import station_fournisseur

class station_citerne_stock_entree(models.Model):
    id = models.BigAutoField(primary_key=True)
    citerne_id = models.ForeignKey(station_citerne, on_delete=models.CASCADE, null=True, db_column='citerne_id')
    fournisseur_id = models.ForeignKey(station_fournisseur, on_delete=models.SET_NULL, null=True, db_column='fournisseur_id')
    qte_initiale = models.FloatField(default=0)
    qte_apro = models.FloatField(null=True, blank=True)
    qte_finale = models.FloatField(null=True, blank=True)
    qte_reelle = models.FloatField(null=True, blank=True,default=0)
    volume_declare = models.FloatField(null=False, blank=True,default=0)
    pu_achat = models.FloatField(null=True, blank=True)
    plaque_camion= models.CharField(max_length=100, null=True, blank=True)
    nom_chauffeur = models.CharField(max_length=255, null=True, blank=True)
    tel_chauffeur = models.CharField(max_length=30, null=True, blank=True)
    num_plombes = models.CharField(max_length=100, null=True, blank=True)
    etat_plombs = models.CharField(max_length=100, null=True, blank=True)
    code_societe=models.CharField(max_length=100,null=True,db_column='code_societe')
    date_insertion = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    user_id = models.ForeignKey(admin_user, on_delete=models.CASCADE, null=True, db_column='user_id')

    class Meta:
        db_table = "station_citerne_stock_entree"
