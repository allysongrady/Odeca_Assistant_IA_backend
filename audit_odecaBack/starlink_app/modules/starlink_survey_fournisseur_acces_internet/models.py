from django.db import models

class starlink_survey_fournisseur_acces_internet(models.Model):
    fournisseur_id = models.BigAutoField(
        primary_key=True,
        db_column='fournisseur_id'
    )
    descr_fournisseur = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        db_column='descr_fournisseur'
    )

    class Meta:
        db_table = 'starlink_survey_fournisseur_acces_internet'
        managed = False 

    def __str__(self):
        return f"{self.fournisseur_id} - {self.descr_fournisseur}"
