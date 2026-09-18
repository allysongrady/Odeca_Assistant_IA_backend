from django.db import models

class PhotoCatalogue(models.Model):
    photo_type_id = models.BigAutoField(primary_key=True, db_column="photo_type_id")
    code_odk = models.CharField(max_length=100, unique=True, db_column="code_odk")
    code_section = models.CharField(max_length=100, db_column="code_section")
    libelle_section = models.CharField(max_length=180, db_column="libelle_section")
    libelle_photo = models.CharField(max_length=180, db_column="libelle_photo")
    description = models.TextField(db_column="description")
    obligatoire = models.BooleanField(default=True, db_column="obligatoire")
    ordre_affichage = models.SmallIntegerField(unique=True, db_column="ordre_affichage")
    actif = models.BooleanField(default=True, db_column="actif")
    created_at = models.DateTimeField(auto_now_add=True, db_column="created_at")

    class Meta:
        managed = False
        db_table = "photo_catalogue"