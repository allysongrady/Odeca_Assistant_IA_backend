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
        'project_id.client_id',
        'project_id.client_id.type_client',
        'project_id.client_id.nature_client',
        'project_id.bailleur_id',
        'project_id.bailleur_id.type_bailleur_id',
        'project_id.statut_id',
        'type_site_id',
        'province_id',
        'commune_id',
        'commune_id.PROVINCE_ID',
        'zone_id',
        'zone_id.COMMUNE_ID',
        'zone_id.COMMUNE_ID.PROVINCE_ID',
        'colline_id',
        'colline_id.ZONE_ID',
        'colline_id.ZONE_ID.COMMUNE_ID',
        'colline_id.ZONE_ID.COMMUNE_ID.PROVINCE_ID',
        'source_energie_id',
        'statut_id',
    ]