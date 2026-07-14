from rest_framework import viewsets
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django.db.models import Q
from .models import starlink_contrat_kits
from .serialisers import J_starlink_contrat_kitsSerializer, I_starlink_contrat_kitsSerializer
from .filters import starlink_contrat_kitsFilter

class starlink_contrat_kitsAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = starlink_contrat_kits.objects.all()
    serializer_class_read = J_starlink_contrat_kitsSerializer
    serializer_class_write = I_starlink_contrat_kitsSerializer
    filterset_class = starlink_contrat_kitsFilter
    search_fields = []
    ordering_fields = ['id', 'kit_id', 'abonnement_id', 'contrat_id']
    ordering = ['id']
    permit_list_expands = ['contrat_id']

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return self.serializer_class_read
        return self.serializer_class_write

 
