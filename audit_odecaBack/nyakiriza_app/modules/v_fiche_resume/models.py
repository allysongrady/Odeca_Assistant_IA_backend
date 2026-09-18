from django.db import models


class VFicheResume(models.Model):
    fiche_id = models.UUIDField(primary_key=True, db_column="fiche_id")
    id_collecte_odk = models.UUIDField(db_column="id_collecte_odk")
    date_collecte = models.DateField(db_column="date_collecte")
    province = models.CharField(max_length=150, db_column="province")
    district = models.CharField(max_length=180, db_column="district")
    commune = models.CharField(max_length=180, db_column="commune")
    site = models.CharField(max_length=250, db_column="site")
    nom_reference = models.CharField(max_length=250, db_column="nom_reference")
    numero_kit = models.CharField(max_length=50, db_column="numero_kit")
    statut = models.CharField(max_length=30, db_column="statut")
    decision_acceptation = models.CharField(
        max_length=30, blank=True, null=True, db_column="decision_acceptation"
    )
    nombre_non_conformites = models.BigIntegerField(
        db_column="nombre_non_conformites"
    )
    nombre_photos_collectees = models.BigIntegerField(
        db_column="nombre_photos_collectees"
    )

    class Meta:
        managed = False
        db_table = "v_fiche_resume"