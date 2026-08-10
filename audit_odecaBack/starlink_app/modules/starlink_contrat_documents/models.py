from django.db import models
from ..starlink_type_document.models import StarlinkTypeDocument
from ..starlink_contrat.models import starlink_contrat

class starlink_contrat_documents(models.Model):
    id = models.AutoField(primary_key=True)
    type_document_id = models.ForeignKey(
        StarlinkTypeDocument,
        on_delete=models.CASCADE,
        null=False,
        db_column='type_document_id',
        related_name='starlink_contrat_documents'
    )
    contrat_id = models.ForeignKey(
        starlink_contrat,
        on_delete=models.CASCADE,
        null=False,
        db_column='contrat_id ',
        related_name='starlink_contrat_documents'
    )
    document_path= models.FileField(upload_to='starlink_contrat_documents/', null=True, db_column='document_path')

    class Meta:
        db_table = 'starlink_contrat_documents'
        db_table_comment = 'starlink'
        managed = False

    def __str__(self):
        return f"Document ID: {self.id}, Type Document ID: {self.type_document_id}, Contrat ID: {self.contrat_id}, Document Path: {self.document_path}"
