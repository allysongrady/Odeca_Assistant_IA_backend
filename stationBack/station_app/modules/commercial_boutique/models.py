from django.db import models
from station_app.modules.commercial_type_boutique.models import commercial_type_boutique


class commercial_boutique(models.Model):
    id = models.BigAutoField(primary_key=True)

    type_boutique_id = models.ForeignKey(
        commercial_type_boutique,
        on_delete=models.CASCADE,
        db_column='type_boutique_id'
    )

    nom = models.CharField(max_length=100,null=True,blank=True,db_column="nom")
    description = models.CharField(max_length=255,null=True,blank=True,db_column="description")
    adresse = models.CharField(max_length=255,null=True,blank=True,db_column="adresse")
    lat = models.CharField(default=-1,null=True,blank=True,db_column="lat")
    lon = models.CharField(default=-1,null=True,blank=True,db_column="lon")
    statut = models.CharField(max_length=50,null=True,blank=True,db_column="statut")
    code_societe = models.CharField(max_length=255,null=True,blank=True,db_column="code_societe")
    # date_insertion = models.DateTimeField(auto_now_add=True,null=True, blank=True)
  
    

    class Meta:
        db_table = 'commercial_boutique'

    def __str__(self):
        return str(self.id)
