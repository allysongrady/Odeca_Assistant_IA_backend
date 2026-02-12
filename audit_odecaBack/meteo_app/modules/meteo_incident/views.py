# views.py

from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoIncident
from .serializers import MeteoIncidentSerializer, InsertMeteoIncidentSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter


class MeteoIncidentAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoIncident.objects.all().order_by('-date_save')
    serializer_class_read = MeteoIncidentSerializer
    serializer_class_write = InsertMeteoIncidentSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    pagination_class = CustomPagination
    
    filterset_fields = [
      'station_id',
      'user_id',
      'user_id__profil_id',
      'user_id__fonction_id',
    ]

    permit_list_expands = [
        'user_id',
        'user_id.profil_id',
        'user_id.fonction_id',
    ]

    search_fields = [
        'station_id',
        'user_id__log_in',
        'user_id__password',
        'user_id__prenom',
        'user_id__telephone',
        'user_id__email_pro',
        'user_id__profil_id__profil_descr',
        'user_id__profil_id__code_societe',
        'user_id__fonction_id__description',
        'user_id__fonction_id__code_societe',
        'user_id__code_societe',
        'user_id__color',
        'code_intervention',
    ]
    