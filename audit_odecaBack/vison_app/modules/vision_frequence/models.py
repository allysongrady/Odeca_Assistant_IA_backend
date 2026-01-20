from django.db import models

class vision_frequence(models.Model):
    id = models.AutoField(primary_key=True)
    description = models.CharField(max_length=255, null=True, blank=True, db_column='descritpion')

    class Meta:
        db_table = '"vision"."vision_frequence"'
        verbose_name = "Vision Frequence"
        verbose_name_plural = "Visions Frequence"

    def __str__(self):
        return self.description or f"Frequence {self.id}"
