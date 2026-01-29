from django.db import models
from datetime import date
from starlink_app.modules.starlink_client.models import StarlinkClient


def upload_starlink_notification(instance, filename):
    today = date.today()
    folder = today.strftime("starlink_notification_%d_%m_%Y")
    return f"{folder}/{filename}"

#============================================================================
class starlink_notification_10_jr_avant(models.Model):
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
    id_client = models.IntegerField(
        null=True,
        blank=True
    )
    
    # id_client = models.ForeignKey(
    #     StarlinkClient,
    #     on_delete=models.CASCADE,
    #     null=True,
    #     blank=True,
    #     db_column='id_client'
    # )
    date_insertion = models.DateTimeField(
        auto_now_add=True,
        null=True,
        db_column="date_insertion"
    )

    class Meta:
        db_table = 'starlink_notification_10_jr_avant'

    def __str__(self):
        return self.message or ""

#======================================================================================


#======================================================================================
class starlink_notification_5_jr_avant(models.Model):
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
    id_client = models.IntegerField(
        null=True,
        blank=True
    )
    
    # id_client = models.ForeignKey(
    #     StarlinkClient,
    #     on_delete=models.CASCADE,
    #     null=True,
    #     blank=True,
    #     db_column='id_client'
    # )
    date_insertion = models.DateTimeField(
        auto_now_add=True,
        null=True,
        db_column="date_insertion"
    )

    class Meta:
        db_table = 'starlink_notification_5_jr_avant'

    def __str__(self):
        return self.message or ""

#======================================================================================

#======================================================================================
class starlink_notification_13_jr_apres(models.Model):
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
    id_client = models.IntegerField(
        null=True,
        blank=True
    )
    
    # id_client = models.ForeignKey(
    #     StarlinkClient,
    #     on_delete=models.CASCADE,
    #     null=True,
    #     blank=True,
    #     db_column='id_client'
    # )
    date_insertion = models.DateTimeField(
        auto_now_add=True,
        null=True,
        db_column="date_insertion"
    )

    class Meta:
        db_table = 'starlink_notification_13_jr_apres'

    def __str__(self):
        return self.message or ""

#======================================================================================
