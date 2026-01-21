from django.db import models

class vision_institution(models.Model):
    id = models.SmallAutoField(primary_key=True)
    description = models.CharField(max_length=255, null=True, blank=True)
    code = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        db_table = '"vision"."vision_institution"' 
        verbose_name = "Vision Institution"
        verbose_name_plural = "Visions Institution"

    def __str__(self):
        return self.code or f"Vision {self.id}"
