from django.db import models
from vison_app.modules.vision_objectif_indicateur_effet.models import vision_objectif_indicateur_effet

class vision_valuer_cible(models.Model):
    ID_INDICATIF_CIBLE = models.ForeignKey(
        vision_objectif_indicateur_effet,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column="ID_INDICATIF_CIBLE"
    )


    VALEUR_CIBLE_2031 = models.CharField(max_length=255,null=True,blank=True,db_column="VALEUR_CIBLE_2031")
    VALEUR_CIBLE_2032 = models.CharField(max_length=255,null=True,blank=True,db_column="VALEUR_CIBLE_2032")
    VALEUR_CIBLE_2033 = models.CharField(max_length=255,null=True,blank=True,db_column="VALEUR_CIBLE_2033")
    VALEUR_CIBLE_2034 = models.CharField(max_length=255,null=True,blank=True,db_column="VALEUR_CIBLE_2034")
    VALEUR_CIBLE_2035 = models.CharField(max_length=255,null=True,blank=True,db_column="VALEUR_CIBLE_2035")
    VALEUR_CIBLE_2036 = models.CharField(max_length=255,null=True,blank=True,db_column="VALEUR_CIBLE_2036")
    VALEUR_CIBLE_2037 = models.CharField(max_length=255,null=True,blank=True,db_column="VALEUR_CIBLE_2037")
    VALEUR_CIBLE_2038 = models.CharField(max_length=255,null=True,blank=True,db_column="VALEUR_CIBLE_2038")
    VALEUR_CIBLE_2039 = models.CharField(max_length=255,null=True,blank=True,db_column="VALEUR_CIBLE_2039")
    VALEUR_CIBLE_2040 = models.CharField(max_length=255,null=True,blank=True,db_column="VALEUR_CIBLE_2040")
    VALEUR_CIBLE_2050 = models.CharField(max_length=255,null=True,blank=True,db_column="VALEUR_CIBLE_2050")
    VALEUR_CIBLE_2060 = models.CharField(max_length=255,null=True,blank=True,db_column="VALEUR_CIBLE_2060")


    class Meta:
        db_table = "vision_valuer_cible"

    def __str__(self):
        return str(self.ID_INDICATIF_CIBLE)
