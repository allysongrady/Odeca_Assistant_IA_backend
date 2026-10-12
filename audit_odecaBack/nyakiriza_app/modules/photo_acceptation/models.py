from django.db import models
from nyakiriza_app.modules.fiche_acceptation.models import FicheAcceptation
from nyakiriza_app.modules.photo_catalogue.models import PhotoCatalogue

def photo_upload_to(instance, filename):
    # fiche_id_id = valeur brute de la FK (la fiche existe déjà à ce stade)
    return f"acceptation/{instance.fiche_id_id}/photos/{filename}"

class PhotoAcceptation(models.Model):
    photo_id = models.BigAutoField(primary_key=True, db_column="photo_id")
    fiche_id = models.ForeignKey(
        FicheAcceptation,
        on_delete=models.CASCADE,
        db_column="fiche_id",
        related_name="photos"
    )
    photo_type_id = models.ForeignKey(
        PhotoCatalogue,
        on_delete=models.RESTRICT,
        db_column="photo_type_id",
        related_name="photos_acceptation"
    )
    uri_fichier = models.FileField(upload_to='acceptation/', blank=True,db_column="uri_fichier")
    nom_fichier = models.CharField(max_length=255, blank=True, null=True, db_column="nom_fichier")
    mime_type = models.CharField(max_length=100, default="image/jpeg", db_column="mime_type")
    taille_octets = models.BigIntegerField(blank=True, null=True, db_column="taille_octets")
    empreinte_sha256 = models.CharField(max_length=64, blank=True, null=True, db_column="empreinte_sha256")
    prise_at = models.DateTimeField(blank=True, null=True, db_column="prise_at")
    latitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True, db_column="latitude")
    longitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True, db_column="longitude")
    created_at = models.DateTimeField(auto_now_add=True, db_column="created_at")

    class Meta:
        managed = False
        db_table = "photo_acceptation"
