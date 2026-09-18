from django.db import models

class RefConformite(models.Model):
    code = models.CharField(max_length=10, primary_key=True, db_column="code")
    libelle = models.CharField(max_length=100, unique=True, db_column="libelle")
    ordre_affichage = models.SmallIntegerField(unique=True, db_column="ordre_affichage")
    actif = models.BooleanField(default=True, db_column="actif")

    class Meta:
        managed = False
        db_table = "ref_conformite"