from django.db import models
from localisation_app.modules.provinces.models import syst_provinces
from localisation_app.modules.communes.models import syst_communes
from localisation_app.modules.zones.models import syst_zones
from cafe_app.modules.cafe_cafeiculteur.models import cafe_cafeiculteur,cafe_cafeiculteur22


class CafeiculteurChamps(models.Model):
    CAFEICULTEUR_CHAMPS_ID = models.AutoField(primary_key=True,db_column='CAFEICULTEUR_CHAMPS_ID')
    CAFEICULTEUR_ID = models.ForeignKey(cafe_cafeiculteur,on_delete=models.SET_NULL,db_column='CAFEICULTEUR_ID',null=True,blank=True)
    NBRE_PIEDS = models.IntegerField(db_column='NBRE_PIEDS',null=True,blank=True)
    SUPERFICIE = models.CharField(max_length=255,db_column='SUPERFICIE',null=True,blank=True)
    PROVINCE_ID = models.ForeignKey(syst_provinces, null=True,on_delete=models.CASCADE,db_column='PROVINCE_ID')
    COMMUNE_ID = models.ForeignKey(syst_communes, null=True,on_delete=models.CASCADE,db_column='COMMUNE_ID')
    ZONE_ID = models.ForeignKey(syst_zones, null=True,on_delete=models.CASCADE,db_column='ZONE_ID')
    COLLINE_ID = models.IntegerField(null=True,db_column="COLLINE_ID")
    SOUS_COLLINE_ID = models.IntegerField(null=True,db_column="SOUS_COLLINE_ID")
    AUTRE_SOUS_COLLINE = models.CharField(max_length=100, null=True,db_column='AUTRE_SOUS_COLLINE')

    class Meta:
        db_table = 'cafe_cafeiculteur_champs'
        verbose_name = 'Champ du Caféiculteur'
        verbose_name_plural = 'Champs des Caféiculteurs'

    def __str__(self):
        return f"Champs ID : {self.CAFEICULTEUR_CHAMPS_ID}"


#====================================================================================
#====================================================================================
#====================================================================================
class CafeiculteurChamps22(models.Model):
    CAFEICULTEUR_CHAMPS_ID = models.AutoField(primary_key=True,db_column='CAFEICULTEUR_CHAMPS_ID')
    CAFEICULTEUR_ID = models.ForeignKey(cafe_cafeiculteur22,on_delete=models.SET_NULL,db_column='CAFEICULTEUR_ID',null=True,blank=True)
    NBRE_PIEDS = models.IntegerField(db_column='NBRE_PIEDS',null=True,blank=True)
    SUPERFICIE = models.CharField(max_length=255,db_column='SUPERFICIE',null=True,blank=True)
    PROVINCE_ID = models.ForeignKey(syst_provinces, null=True,on_delete=models.CASCADE,db_column='PROVINCE_ID')
    COMMUNE_ID = models.ForeignKey(syst_communes, null=True,on_delete=models.CASCADE,db_column='COMMUNE_ID')
    ZONE_ID = models.ForeignKey(syst_zones, null=True,on_delete=models.CASCADE,db_column='ZONE_ID')
    COLLINE_ID = models.IntegerField(null=True,db_column="COLLINE_ID")
    SOUS_COLLINE_ID = models.IntegerField(null=True,db_column="SOUS_COLLINE_ID")
    AUTRE_SOUS_COLLINE = models.CharField(max_length=100, null=True,db_column='AUTRE_SOUS_COLLINE')

    class Meta:
        db_table = 'cafe_cafeiculteur_champs22'
        verbose_name = 'Champ du Caféiculteur'
        verbose_name_plural = 'Champs des Caféiculteurs'

    def __str__(self):
        return f"Champs ID : {self.CAFEICULTEUR_CHAMPS_ID}"
