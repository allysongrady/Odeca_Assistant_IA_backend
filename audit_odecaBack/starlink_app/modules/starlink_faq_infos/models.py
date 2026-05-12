from django.db import models
from ..starlink_faq_type_question.models import StarlinkFaqTypeQuestion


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
    path_image = models.CharField(max_length=255, null=True, blank=True)
    path_video = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        db_table = 'starlink_faq_infos'
        managed = False

    def __str__(self):
        return f"FAQ #{self.id}"
