import uuid
from django.db import models
from nyakiriza_app.modules.installation.models import Installation


class FicheAcceptation(models.Model):
    fiche_id = models.UUIDField(
        primary_key=True, default=uuid.uuid4, db_column="fiche_id"
    )
    installation_id = models.ForeignKey(
        Installation,
        on_delete=models.RESTRICT,
        db_column="installation_id",
        related_name="fiches",
    )
    id_collecte_odk = models.UUIDField(
        unique=True, db_column="id_collecte_odk"
    )
    version_formulaire = models.CharField(
        max_length=30, default="2026091506", db_column="version_formulaire"
    )
    date_collecte = models.DateField(db_column="date_collecte")
    debut_collecte = models.DateTimeField(
        blank=True, null=True, db_column="debut_collecte"
    )
    fin_collecte = models.DateTimeField(
        blank=True, null=True, db_column="fin_collecte"
    )
    appareil = models.CharField(
        max_length=255, blank=True, null=True, db_column="appareil"
    )
    latitude_collectee = models.DecimalField(
        max_digits=9, decimal_places=6, db_column="latitude_collectee"
    )
    longitude_collectee = models.DecimalField(
        max_digits=9, decimal_places=6, db_column="longitude_collectee"
    )
    altitude_m = models.DecimalField(
        max_digits=8, decimal_places=2, blank=True, null=True, db_column="altitude_m"
    )
    precision_gps_m = models.DecimalField(
        max_digits=8, decimal_places=2, blank=True, null=True, db_column="precision_gps_m"
    )
    statut = models.CharField(
        max_length=30, default="brouillon", db_column="statut"
    )
    decision_acceptation = models.CharField(
        max_length=30, blank=True, null=True, db_column="decision_acceptation"
    )
    reserves = models.TextField(blank=True, null=True, db_column="reserves")
    modifications_apporter = models.TextField(
        blank=True, null=True, db_column="modifications_apporter"
    )
    date_limite_correction = models.DateField(
        blank=True, null=True, db_column="date_limite_correction"
    )
    nom_representant_site = models.CharField(
        max_length=180, blank=True, null=True, db_column="nom_representant_site"
    )
    fonction_representant_site = models.CharField(
        max_length=180,
        blank=True,
        null=True,
        db_column="fonction_representant_site",
    )
    nom_controleur = models.CharField(
        max_length=180, blank=True, null=True, db_column="nom_controleur"
    )
    soumis_at = models.DateTimeField(
        blank=True, null=True, db_column="soumis_at"
    )
    valide_at = models.DateTimeField(
        blank=True, null=True, db_column="valide_at"
    )
    created_at = models.DateTimeField(
        auto_now_add=True, db_column="created_at"
    )
    updated_at = models.DateTimeField(auto_now=True, db_column="updated_at")

    class Meta:
        managed = False
        db_table = "fiche_acceptation"