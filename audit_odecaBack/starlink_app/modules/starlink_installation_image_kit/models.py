from django.db import models
from starlink_app.modules.starlink_installation.models import starlink_installation


class starlink_installation_image_kit(models.Model):
    id_installation_image = models.AutoField(primary_key=True)
    id_installation = models.ForeignKey(starlink_installation, on_delete=models.CASCADE, blank=True, null=True, db_column='id_installation')
    path_kit_image=models.ImageField(upload_to='path_kit_image/', null=True, blank=True, db_column='path_kit_image')
    description_image=models.TextField(null=True, blank=True, db_column='description_image')
    class Meta:
        db_table = 'starlink_installation_image_kit'
        ordering = ['-id_installation_image']

    def __str__(self):
        return f"Survey Image {self.id_installation_image}"