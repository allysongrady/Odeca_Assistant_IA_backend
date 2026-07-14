from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from .serialisers import J_sitesSerializer, I_sitesSerializer
from .models import sites
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter


class sitesAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = sites.objects.all().order_by('-date_creation')
    serializer_class_read = J_sitesSerializer
    serializer_class_write = I_sitesSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    search_fields = ['code_site', 'nom_site', 'responsable_site']
    filterset_fields = [
        'project_id',
        'type_site_id',
        'province_id',
        'commune_id',
        'zone_id',
        'colline_id',
        'source_energie_id',
        'statut_id',
    ]
    permit_list_expands = [
        'project_id',
        'type_site_id',
        'province_id',
        'commune_id',
        'zone_id',
        'colline_id',
        'source_energie_id',
        'statut_id',
        'project_id.client_id',
        'project_id.bailleur_id',
    ]
