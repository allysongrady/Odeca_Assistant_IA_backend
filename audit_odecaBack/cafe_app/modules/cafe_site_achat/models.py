from cafe_app.modules.cafe_site.models import cafe_site
from localisation_app.modules.provinces.models import syst_provinces
from localisation_app.modules.communes.models import syst_communes
from localisation_app.modules.zones.models import syst_zones
from cafe_app.modules.cafe_site_type.models import cafe_site_type
from cafe_app.modules.cafe_site_proprio.models import cafe_site_proprio
from django.db import models



class cafe_site_achat(models.Model):
    ACHAT_ID =models.AutoField(primary_key=True,db_column='ACHAT_ID')
    CODE_CAFEICULTEUR = models.CharField(max_length=100, null=True,db_column='CODE_CAFEICULTEUR')
    QTE = models.FloatField( null=True,db_column='QTE', default=0)
    QTE_B = models.FloatField( null=True,db_column='QTE_B', default=0)
    QTE_A = models.FloatField( null=True,db_column='QTE_A',default=0)
    LATITUDE = models.CharField(max_length=100, null=True,db_column='LATITUDE')
    LONGITUDE = models.CharField(max_length=100, null=True,db_column='LONGITUDE')
    DEVICE_ID=models.CharField(max_length=100, null=True,db_column='DEVICE_ID')
    DATE_ACHAT=models.DateField(null=True,db_column='DATE_ACHAT')
    PHOTO = models.ImageField(upload_to="cafe_site_achat/PHOTO",max_length=300,null=True,db_column='PHOTO')
    PROVINCE_ID = models.ForeignKey(syst_provinces, null=True,on_delete=models.CASCADE,db_column='PROVINCE_ID')
    COMMUNE_ID = models.ForeignKey(syst_communes, null=True,on_delete=models.CASCADE,db_column='COMMUNE_ID')
    ZONE_ID = models.ForeignKey(syst_zones, null=True,on_delete=models.CASCADE,db_column='ZONE_ID')
    COLLINE_ID=models.IntegerField(null=True,db_column='COLLINE_ID')
    # COLLINE_ID=models.ForeignKey(syst_collines, null=True,on_delete=models.CASCADE,db_column='COLLINE_ID')
    PROPRIETAIRE_SITE_ID = models.ForeignKey(cafe_site_proprio, null=True,on_delete=models.CASCADE,db_column='PROPRIETAIRE_SITE_ID')
    TYPE_SITE_ID = models.ForeignKey(cafe_site_type, null=True,on_delete=models.CASCADE,db_column='TYPE_SITE_ID')
    SITE_ID = models.ForeignKey(cafe_site, null=True,on_delete=models.CASCADE,db_column='SITE_ID')
    NOM_CAFEICULTEUR = models.CharField(max_length=100, null=True,db_column='NOM_CAFEICULTEUR')
    NUMERO_FICHE = models.CharField(max_length=50, null=True,db_column='NUMERO_FICHE')
    NUMERO_RECU = models.CharField(max_length=50, null=True,db_column='NUMERO_RECU')
    PAGE = models.IntegerField( null=True,db_column='PAGE')
    RT=models.IntegerField(null=False,default=0,db_column="RT")
    IS_DOUBLON=models.SmallIntegerField(null=True,default=0,db_column="IS_DOUBLON")
    DATE_INSERTION = models.DateTimeField(auto_now_add=True,db_column='DATE_INSERTION')
    SOURCE_TABLE = models.CharField(max_length=20, null=True,db_column='SOURCE_TABLE')
    JSON_ID=models.IntegerField(null=True,default=0,db_column="JSON_ID")
    IS_FORMATION=models.BooleanField(null=True,default=False,db_column="IS_FORMATION")
    
    def __str__(self):
        return str(self.CODE_CAFEICULTEUR)
    class Meta:
        db_table = 'cafe_site_achat'

