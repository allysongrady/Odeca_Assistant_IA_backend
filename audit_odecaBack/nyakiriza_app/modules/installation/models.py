import uuid
from django.db import models
from nyakiriza_app.modules.site_reference.models import SiteReference


class Installation(models.Model):
    installation_id = models.UUIDField(
        primary_key=True, default=uuid.uuid4, db_column="installation_id"
    )
    site_reference_id = models.ForeignKey(
        SiteReference,
        on_delete=models.RESTRICT,
        db_column="site_reference_id",
        related_name="installations",
    )
    date_installation = models.DateField(db_column="date_installation")
    numero_kit = models.CharField(
        max_length=50, unique=True, db_column="numero_kit"
    )
    numero_serie_antenne = models.CharField(
        max_length=100, unique=True, db_column="numero_serie_antenne"
    )
    numero_serie_routeur = models.CharField(
        max_length=100, unique=True, db_column="numero_serie_routeur"
    )
    numero_serie_qos = models.CharField(
        max_length=100, unique=True, db_column="numero_serie_qos"
    )
    ssid_wifi = models.CharField(max_length=100, db_column="ssid_wifi")
    emplacement_community = models.TextField(
        blank=True, null=True, db_column="emplacement_community"
    )
    longueur_ethernet_m = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        blank=True,
        null=True,
        db_column="longueur_ethernet_m",
    )
    actif = models.BooleanField(default=True, db_column="actif")
    created_at = models.DateTimeField(
        auto_now_add=True, db_column="created_at"
    )
    updated_at = models.DateTimeField(auto_now=True, db_column="updated_at")

    class Meta:
        managed = False
        db_table = "installation"