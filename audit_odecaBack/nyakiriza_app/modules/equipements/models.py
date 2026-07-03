from django.db import models

class equipements(models.Model):
    id = models.AutoField(primary_key=True, db_column="id")
    type_equipement_id = models.IntegerField(db_column="type_equipement_id")
    numero_serie = models.CharField(max_length=100, db_column="numero_serie", unique=True, null=True, blank=True)
    device_id = models.CharField(max_length=100, db_column="device_id", unique=True, null=True, blank=True)
    numero_kit = models.CharField(max_length=50, db_column="numero_kit", unique=True, null=True, blank=True)
    ligne_service = models.CharField(max_length=100, db_column="ligne_service", unique=True, null=True, blank=True)
    statut_id = models.IntegerField(db_column="statut_id", default=1)
    entrepot_id = models.IntegerField(db_column="entrepot_id", null=True, blank=True)
    projet_id = models.IntegerField(db_column="projet_id", null=True, blank=True)
    date_fin_garantie = models.DateField(db_column="date_fin_garantie", null=True, blank=True)
    date_creation = models.DateTimeField(db_column="date_creation", auto_now_add=True)
    date_modification = models.DateTimeField(db_column="date_modification", auto_now=True)

    class Meta:
        db_table = "equipements"
        managed = False  # Si la table existe déjà dans la base de données

    def __str__(self):
        return f"{self.numero_serie} - {self.device_id}"