from rest_framework import viewsets
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django.db.models import Q
from .models import starlink_contrat_documents
from .serialisers import J_starlink_contrat_documentsSerializer, I_starlink_contrat_documentsSerializer
from .filters import starlink_contrat_documentsFilter

class starlink_contrat_documentsAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = starlink_contrat_documents.objects.all()
    serializer_class_read = J_starlink_contrat_documentsSerializer
    serializer_class_write = I_starlink_contrat_documentsSerializer
    filterset_class = starlink_contrat_documentsFilter
    search_fields = []
    ordering_fields = ['id', 'type_document_id', 'contrat_id']
    ordering = ['id']
    permit_list_expands = ['type_document_id']

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return self.serializer_class_read
        return self.serializer_class_write

 
