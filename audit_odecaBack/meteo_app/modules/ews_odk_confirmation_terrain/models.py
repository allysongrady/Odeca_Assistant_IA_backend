# models.py
from django.db import models


class OdkConfirmationJson(models.Model):
    id_json = models.BigAutoField(primary_key=True)
    json = models.TextField()  # NOT NULL
    traiter = models.SmallIntegerField(default=0)  # NOT NULL DEFAULT 0
    date_insertion = models.DateTimeField(auto_now_add=True)  # DEFAULT NOW()

    class Meta:
        db_table = 'odk_confirmation_json'
     
    def __str__(self):
        return f"ODK raw #{self.id_json} traiter={self.traiter}"

