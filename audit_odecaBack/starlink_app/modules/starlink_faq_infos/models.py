from django.db import models
from ..starlink_faq_type_question.models import StarlinkFaqTypeQuestion


def upload_faq_image(instance, filename):
    return f"faq/images/{filename}"

def upload_faq_video(instance, filename):
    return f"faq/videos/{filename}"


class StarlinkFaqInfos(models.Model):
    id = models.AutoField(primary_key=True)
    type_question_id = models.ForeignKey(
        StarlinkFaqTypeQuestion,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column='type_question_id'
    )
    description = models.TextField(null=True, blank=True)
    path_image = models.FileField(upload_to=upload_faq_image, null=True, blank=True, db_column='path_image')
    path_video = models.FileField(upload_to=upload_faq_video, null=True, blank=True, db_column='path_video')

    class Meta:
        db_table = 'starlink_faq_infos'
        managed = False

    def __str__(self):
        return f"FAQ #{self.id}"
