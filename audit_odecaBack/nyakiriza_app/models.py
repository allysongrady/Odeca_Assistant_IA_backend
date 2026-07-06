from django.db import models

# Create your models here.

class TypeEquipement(models.Model):
    id = models.AutoField(primary_key=True)
    code = models.CharField(max_length=50, unique=True)
    description = models.CharField(max_length=100)

    class Meta:
        db_table = '"nyakiriza"."type_equipement"'
        managed = False

    def __str__(self):
        return f"{self.code} - {self.description}"


class StatutEquipement(models.Model):
    id = models.AutoField(primary_key=True)
    libelle = models.CharField(max_length=100, unique=True)

    class Meta:
        db_table = '"nyakiriza"."statut_equipement"'
        managed = False

    def __str__(self):
        return self.libelle


class Equipement(models.Model):
    id = models.AutoField(primary_key=True)
    type_equipement = models.ForeignKey(
        TypeEquipement,
        on_delete=models.PROTECT,
        db_column="type_equipement_id",
        related_name="equipements",
    )
    numero_serie = models.CharField(max_length=100, unique=True, null=True, blank=True)
    device_id = models.CharField(max_length=100, unique=True, null=True, blank=True)
    numero_kit = models.CharField(max_length=50, unique=True, null=True, blank=True)
    ligne_service = models.CharField(max_length=100, unique=True, null=True, blank=True)
    statut = models.ForeignKey(
        StatutEquipement,
        on_delete=models.PROTECT,
        db_column="statut_id",
        related_name="equipements",
        default=1,
    )
    entrepot_id = models.IntegerField(null=True, blank=True)
    projet_id = models.IntegerField(null=True, blank=True)
    date_fin_garantie = models.DateField(null=True, blank=True)
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = '"nyakiriza"."equipements"'
        managed = False

    def __str__(self):
        return self.numero_serie or self.device_id or self.numero_kit or f"Equipement {self.id}"
class TypeMouvement(models.Model):
    id = models.AutoField(primary_key=True)
    code = models.CharField(max_length=50, unique=True)
    libelle = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)

    class Meta:
        db_table = '"nyakiriza"."type_mouvement"'
        managed = False

    def __str__(self):
        return f"{self.code} - {self.libelle}"
