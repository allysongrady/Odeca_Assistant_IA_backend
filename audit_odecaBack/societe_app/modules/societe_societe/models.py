from django.db import models
from localisation_app.modules.syst_pays.models import syst_pays

class societe_societe(models.Model):
    id=models.AutoField(primary_key=True)
    raison_social=models.CharField(max_length=255,null=True)
    pays_id = models.ForeignKey(syst_pays, null=True, on_delete=models.SET_NULL,db_column="pays_id")
    responsable=models.CharField(max_length=255,null=True)
    telephone=models.CharField(max_length=50,null=True)
    email=models.EmailField(null=False,unique=True)
    statut=models.SmallIntegerField(null=True)
    logo=models.ImageField(upload_to="logo/image/")
    date_creation=models.DateTimeField(auto_now_add=True,null=True)
    code_societe=models.CharField(max_length=255,null=True)
    color=models.CharField(max_length=255,null=True)
   
    class Meta:    
        db_table = 'societe_societe'
    def __str__(self):
        return self.code_societe