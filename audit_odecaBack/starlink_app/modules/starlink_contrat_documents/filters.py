
from django.db import models
from django.db.models import Q
from django_filters import rest_framework as filters
from .models import starlink_contrat_documents

class starlink_contrat_documentsFilter(filters.FilterSet):


    class Meta:
        model = starlink_contrat_documents
        fields = [
            'type_document_id', 'contrat_id'
        ]

