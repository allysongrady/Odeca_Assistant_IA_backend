from django.db import models

from nyakiriza_app.models import TypeEquipement


class Stock(models.Model):
    stock_id = models.AutoField(primary_key=True)
    type_equipement_id = models.OneToOneField(
        TypeEquipement,
        on_delete=models.PROTECT,
        db_column="type_equipement_id",
        related_name="stock",
    )
    quantite = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = '"nyakiriza"."stock"'
        managed = False

    def __str__(self):
        return f"Stock {self.type_equipement_id} - {self.quantite}"
