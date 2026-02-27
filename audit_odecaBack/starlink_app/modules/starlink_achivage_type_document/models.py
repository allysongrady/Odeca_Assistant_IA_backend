from django.db import models

class starlink_achivage_type_document(models.Model):
    id_type_doc = models.BigAutoField(
        primary_key=True,
        db_column='id_type_doc'
    )
    desc_type_doc = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        db_column='desc_type_doc'
    )

    class Meta:
        db_table = 'starlink_achivage_type_document'
        managed = False 

    def __str__(self):
        return f"{self.id_type_doc} - {self.desc_type_doc}"
