from django.db import models


class StarlinkTypeRecouvrement(models.Model):
    id = models.AutoField(primary_key=True, db_column='id')
    libelle = models.CharField(max_length=70, db_column='libelle')

    class Meta:
        db_table = 'starlink_type_recouvrement'
        managed = False

    def __str__(self):
        return self.libelle
