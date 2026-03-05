from .serialisers import J_starlink_installationSerializer,I_starlink_installationSerializer
from cafe_app.utils import CustomPagination
from .models import starlink_installation
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filters import starlink_installationFilter
from django.db import transaction
from rest_framework.response import Response
from rest_framework import status
from gestionUtilisateur.utils import DynamicExpandMixin

class starlink_installationAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = starlink_installation.objects.all().order_by('-date_insertion')
    serializer_class_read = J_starlink_installationSerializer
    serializer_class_write = I_starlink_installationSerializer
    filterset_class = starlink_installationFilter
    permit_list_expands = [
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
    'id_json',
    
        ]
    pagination_class=CustomPagination
    
      
   



