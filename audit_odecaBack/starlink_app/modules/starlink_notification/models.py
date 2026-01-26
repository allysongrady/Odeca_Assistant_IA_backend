from django.db import models
from gestionUtilisateur.modules.admin_user.models import admin_user_new
from datetime import date


def upload_starlink_notification(instance, filename):
    today = date.today()
    folder = today.strftime("starlink_notification_%d_%m_%Y")
    return f"{folder}/{filename}"


class starlink_notification(models.Model):
    document = models.FileField(
        upload_to=upload_starlink_notification,
        null=True,
        blank=True
    )
    message = models.TextField(
        null=True,
        blank=True,
        db_column="message"
    )
    email = models.EmailField(
        max_length=255,
        null=True,
        blank=True
    )
    id_user = models.IntegerField(
        null=True,
        blank=True
    )
    
    # id_user = models.ForeignKey(
    #     admin_user_new,
    #     on_delete=models.CASCADE,
    #     null=True,
    #     blank=True,
    #     db_column='id_user'
    # )
    date_insertion = models.DateTimeField(
        auto_now_add=True,
        null=True,
        db_column="date_insertion"
    )

    class Meta:
        db_table = 'starlink_notification'

    def __str__(self):
        return self.message or ""
