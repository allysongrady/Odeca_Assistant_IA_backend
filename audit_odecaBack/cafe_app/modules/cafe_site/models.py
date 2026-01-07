from django.db import models
from localisation_app.modules.provinces.models import syst_provinces
from localisation_app.modules.communes.models import syst_communes
from localisation_app.modules.zones.models import syst_zones

from cafe_app.modules.cafe_site_type.models import cafe_site_type
# from cafe_app.modules.cafe_site_proprio.models import *
from cafe_app.modules.cafe_site_proprio.models import cafe_site_proprio


# =========================
# MODEL BA_COMMANDE HISTORIQUE
# =============================
class cafe_site(models.Model):
    SITE_ID =models.AutoField(primary_key=True,db_column='SITE_ID')
    SITE = models.CharField(max_length=100, null=True,db_column='SITE')
    LATITUDE = models.CharField(max_length=100, null=True,db_column='LATITUDE')
    LONGITUDE = models.CharField(max_length=100, null=True,db_column='LONGITUDE')
    LIEU_DESTINATION = models.CharField(max_length=100, null=True,db_column='LIEU_DESTINATION')
    IS_ODECA = models.SmallIntegerField(default=1,null=False,db_column='IS_ODECA')
    PROVINCE_ID = models.ForeignKey(syst_provinces, null=True,on_delete=models.CASCADE,db_column='PROVINCE_ID')
    COMMUNE_ID = models.ForeignKey(syst_communes, null=True,on_delete=models.CASCADE,db_column='COMMUNE_ID')
    ZONE_ID = models.ForeignKey(syst_zones, null=True,on_delete=models.CASCADE,db_column='ZONE_ID')
    COLINNE_ID = models.IntegerField(null=True,db_column='COLINNE_ID')

    TYPE_SITE_ID = models.ForeignKey(cafe_site_type, null=True,on_delete=models.CASCADE,db_column='TYPE_SITE_ID')
    PROPRIETAIRE_SITE_ID = models.ForeignKey(cafe_site_proprio, null=True,on_delete=models.CASCADE,db_column='PROPRIETAIRE_SITE_ID')
    PREVISION = models.FloatField(null=True,db_column="PREVISION")
    CA = models.FloatField(null=True,db_column="CA")
    REGION_ID = models.IntegerField(null=True,db_column="REGION_ID")
    COLLINE_AUTRE = models.CharField(max_length=100, null=True,db_column='COLLINE_AUTRE')
    SOUS_COLLINE_AUTRE = models.CharField(max_length=100, null=True,db_column='SOUS_COLLINE_AUTRE')
    
    CB = models.FloatField(null=True,db_column="CB")
    CAB = models.FloatField(null=True,db_column="CAB")
    PARCHE = models.FloatField(null=True,db_column="PARCHE")
    REMISE = models.FloatField(null=True,db_column="REMISE")
    PARCHE_RECEPTIONNE = models.FloatField(null=True,db_column="PARCHE_RECEPTIONNE")
    PARCHE_USINE = models.FloatField(null=True,db_column="PARCHE_USINE")
    CAFE_VERT_PRODUIT = models.FloatField(null=True,db_column="CAFE_VERT_PRODUIT")
    RC = models.CharField(max_length=255, null=True,db_column='RC')
    STATUT = models.CharField(max_length=255, null=True,db_column='STATUT')
    NIF= models.CharField(max_length=255, null=True,db_column='NIF')
    ADRESS_TEL= models.CharField(max_length=255, null=True,db_column='ADRESS_TEL')
    TEL_RESPONSABLE= models.CharField(max_length=255, null=True,db_column='TEL_RESPONSABLE')
    ACTE_ENGAGEMENT= models.CharField(max_length=255, null=True,db_column='ACTE_ENGAGEMENT')
    ATTESTATION= models.FileField( null=True,upload_to="cafe_site/ATTESTATION",db_column='ATTESTATION')
    LICENCE= models.FileField( null=True,upload_to="cafe_site/LICENCE",db_column='LICENCE')
    RESPONSABLE= models.CharField(max_length=255, null=True,db_column='RESPONSABLE')
    CAPACITE_FIN= models.CharField(max_length=255, null=True,db_column='CAPACITE_FIN') 
    SECTEUR= models.CharField(max_length=255, null=True,db_column='SECTEUR') 
    CONFIRM= models.SmallIntegerField(default=0,null=False,db_column='CONFIRM')
    DATE_CONFIRM= models.DateTimeField(null=True,db_column='DATE_CONFIRM')
    DATE_INSERTION= models.DateTimeField(null=True,db_column='DATE_INSERTION')
    CNI = models.CharField(max_length=255, null=True,db_column='CNI')
    SOUS_COLLINE_ID = models.IntegerField(null=True,db_column='SOUS_COLLINE_ID')
    RT=models.IntegerField(null=False,db_column='RT',default=0)
    IS_DOUBLON=models.SmallIntegerField(null=True,default=0,db_column="IS_DOUBLON")
    EMAIL_RESPONSABLE= models.CharField(max_length=255, null=True,db_column='EMAIL_RESPONSABLE') 
    DEVICEID= models.CharField(max_length=255, null=True,db_column='DEVICEID') 
    
    
    def __str__(self):
        return str(self.SITE)
    class Meta:
        # managed=False
        db_table = 'cafe_site'
