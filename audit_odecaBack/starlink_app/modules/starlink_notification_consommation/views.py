from .models import starlink_notification_consommation
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import *
from cafe_app.utils import CustomPagination
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

class starlink_notification_consommationAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = starlink_notification_consommation.objects.all().order_by('id')
    serializer_class = starlink_notification_consommationSerializer
    pagination_class = CustomPagination
    filter_backends = [DjangoFilterBackend,SearchFilter]
    filterset_fields = ["id","type","service_line","site","client_id","code_client"]
    search_fields = ["service_line","code_client"]
    permit_list_expands = ['client_id']
    