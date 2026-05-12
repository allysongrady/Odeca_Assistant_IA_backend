from django.db import models


class StarlinkFaqTypeQuestion(models.Model):
    id = models.AutoField(primary_key=True)
    description = models.CharField(max_length=100, null=False)

    class Meta:
        db_table = 'starlink_faq_type_question'
        managed = False

    def __str__(self):
        return self.description
