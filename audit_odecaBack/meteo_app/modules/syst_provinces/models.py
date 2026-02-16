from django.db import models
class syst_provinces(models.Model):
    province_id = models.IntegerField(primary_key=True, db_column="province_id")
    province_name = models.CharField(max_length=100)
    province_latitude = models.FloatField(default=-1)
    province_longitude = models.FloatField(default=-1)
    objectif = models.CharField(max_length=20)

    class Meta:
        db_table = "syst_provinces"

    def __str__(self):
        return self.province_name
