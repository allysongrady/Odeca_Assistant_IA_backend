# views.py
from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import HistoriqueContactClient
from .serialisers import J_HistoriqueContactClientSerializer,I_HistoriqueContactClientSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

class HistoriqueContactClientAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = HistoriqueContactClient.objects.all().order_by('-DATE_INSERTION')
    serializer_class_read=J_HistoriqueContactClientSerializer
    serializer_class_write = I_HistoriqueContactClientSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    pagination_class=CustomPagination 
    search_fields = [
        'COMMENTAIRE'
    ]
    filterset_fields = [
        'ID_CONTACT_CLIENT',
        'STATUT_ID',
        'USER_ID',
    ]
    permit_list_expands = [
        'ID_CONTACT_CLIENT',
        'ID_CONTACT_CLIENT__TYPE_CLIENT',
        'ID_CONTACT_CLIENT__ID_STATUT_CONTACT',
        'STATUT_ID',
        'USER_ID',
        'USER_ID__profil_id'
    ]