from django.db import models

class SignatureCatalogue(models.Model):
    signature_type_id = models.BigAutoField(primary_key=True, db_column="signature_type_id")
    code_odk = models.CharField(max_length=100, unique=True, db_column="code_odk")
    libelle = models.CharField(max_length=180, db_column="libelle")
    ordre_affichage = models.SmallIntegerField(unique=True, db_column="ordre_affichage")
    actif = models.BooleanField(default=True, db_column="actif")

    class Meta:
        managed = False
        db_table = "signature_catalogue"