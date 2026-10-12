from django.db import models


class starlink_proforma_client(models.Model):
    # 1: En attente, 2: Validée, 3: Rejetée, 4: Facturée.
    STATUT_VALIDATION_EN_ATTENTE = 1
    STATUT_VALIDATION_VALIDEE = 2
    STATUT_VALIDATION_REJETEE = 3
    STATUT_VALIDATION_FACTUREE = 4

    id_proforma_client = models.AutoField(primary_key=True)
    nom_client = models.CharField(max_length=255)
    person_contact = models.CharField(max_length=255, null=True, blank=True)
    is_survey = models.SmallIntegerField(default=0)
    code_user = models.CharField(max_length=255, null=True, blank=True)
    adresse = models.CharField(max_length=255, null=True, blank=True)
    nif = models.CharField(max_length=50, null=True, blank=True)
    proforma_type = models.CharField(max_length=30, null=True, blank=True)
    telephone_client = models.CharField(max_length=30)
    # path_profomat = models.CharField(max_length=255, null=True, blank=True)
    path_profomat = models.FileField(null=True, blank=True, upload_to='starlink_proforma_client/',db_column='path_profomat')
    reference_proforma = models.CharField(max_length=255)
    email_client = models.CharField(max_length=255)
    date_insertion = models.DateTimeField(auto_now_add=True)
    is_installation = models.SmallIntegerField(null=True, blank=True)
    is_support = models.SmallIntegerField(null=True, blank=True)
    is_ott = models.SmallIntegerField(null=True, blank=True)
    est_notifier = models.SmallIntegerField(default=0, null=True, blank=True)
    remise=models.FloatField(null=True, blank=True,db_column="remise")
    is_support_original=models.FloatField(null=True, blank=True,db_column="is_support_original")
    has_remise=models.BooleanField(default=False,db_column="has_remise")
    statut_validation = models.SmallIntegerField(
        choices=[
            (STATUT_VALIDATION_EN_ATTENTE, 'En attente'),
            (STATUT_VALIDATION_VALIDEE, 'Validée'),
            (STATUT_VALIDATION_REJETEE, 'Rejetée'),
            (STATUT_VALIDATION_FACTUREE, 'Facturée'),
        ],
        default=STATUT_VALIDATION_EN_ATTENTE,
        db_column='statut_validation',
    )
    

    class Meta:
        db_table = '"starlink"."starlink_proforma_client"'
        verbose_name = "Starlink Proforma Client"
        verbose_name_plural = "Starlink Proforma Clients"

    def __str__(self):
        return f"{self.nom_client} - {self.reference_proforma}"
