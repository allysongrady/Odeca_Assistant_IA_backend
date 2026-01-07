from django.db import models
# from localisation_app.modules.provinces.models import syst_provinces
# from localisation_app.modules.communes.models import syst_communes
# from localisation_app.modules.zones.models import syst_zones

class cafe_cafeiculteur(models.Model):
    CAFEICULTEUR_ID =models.AutoField(primary_key=True,db_column='CAFEICULTEUR_ID')
    NOM = models.CharField(max_length=100, null=True,db_column='NOM')
    PRENOM = models.CharField(max_length=100, null=True,db_column='PRENOM')
    TELEPHONE = models.CharField(max_length=100, null=True,db_column='TELEPHONE')
    CNI = models.CharField(max_length=100, null=True,db_column='CNI')
    DATE_NAISSANCE=models.DateField(null=True,db_column="DATE_NAISSANCE")
    SEXE = models.CharField(max_length=100, null=True,db_column='SEXE')
    SUPERFICIE = models.CharField(max_length=100, null=True,db_column='SUPERFICIE')
    # PROVINCE_ID = models.ForeignKey(syst_provinces, null=True,on_delete=models.CASCADE,db_column='PROVINCE_ID')
    # COMMUNE_ID = models.ForeignKey(syst_communes, null=True,on_delete=models.CASCADE,db_column='COMMUNE_ID')
    # ZONE_ID = models.ForeignKey(syst_zones, null=True,on_delete=models.CASCADE,db_column='ZONE_ID')
    COLLINE_ID = models.IntegerField(null=True,db_column="COLLINE_ID")
    SOUS_COLLINE_ID = models.IntegerField(null=True,db_column="SOUS_COLLINE_ID")
    AUTRE_SOUS_COLLINE = models.CharField(max_length=100, null=True,db_column='AUTRE_SOUS_COLLINE')
    PHOTO = models.ImageField(upload_to="cafe_cafeiculteur/PHOTO",max_length=300,null=True,db_column='PHOTO')
    LONGITUDE = models.CharField(max_length=100, null=True,db_column='LONGITUDE')
    LATITUDE = models.CharField(max_length=100, null=True,db_column='LATITUDE')
    DEVICEID = models.CharField(max_length=100, null=True,db_column='DEVICEID')
    CODE = models.CharField(max_length=100, null=True,db_column='CODE')
    BANQUE = models.CharField(max_length=255, null=True,db_column='BANQUE')
    NUMERO_COMPTE = models.CharField(max_length=50, null=True,db_column='NUMERO_COMPTE')
    TELEPHONE_PAIEMENT = models.CharField(max_length=50, null=True,db_column='TELEPHONE_PAIEMENT')
    RELATION = models.CharField(max_length=100, null=True,db_column='RELATION')
    PROPRIETAIRE = models.CharField(max_length=100, null=True,db_column='PROPRIETAIRE')
    NBRE_CHAMPS = models.IntegerField(null=True,db_column="NBRE_CHAMPS")
    APPARTENANCE_TEL = models.IntegerField(null=True,db_column="APPARTENANCE_TEL")
    REFERENCE_ID = models.IntegerField(null=True,db_column="REFERENCE_ID")
    RT=models.IntegerField(null=False,default=0,db_column="RT")
    IS_CENTRE=models.SmallIntegerField(null=True,db_column="IS_CENTRE")
    IS_DOUBLON=models.SmallIntegerField(null=True,default=0,db_column="IS_DOUBLON")
    NBRE_PIEDS=models.IntegerField(null=True,db_column="NBRE_PIEDS")
    DATE_INSERTION=models.DateTimeField(null=True,db_column="DATE_INSERTION")
    SOURCE_TABLE=models.CharField(max_length=20, null=True,db_column="SOURCE_TABLE")
    DOUBLONAL=models.SmallIntegerField(null=True,default=0,db_column="DOUBLONAL")
    JSON_ID=models.IntegerField(null=True,default=0,db_column="JSON_ID")
    IS_FORMATION=models.BooleanField(null=True,default=False,db_column="IS_FORMATION")
    
    def __str__(self):
        return self.NOM
    class Meta:
        db_table = 'cafe_cafeiculteur'
        
