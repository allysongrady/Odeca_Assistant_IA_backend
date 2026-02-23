from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoCommunautaireRole
from .serializers import MeteoCommunautaireRoleSerializer, InsertMeteoCommunautaireRoleSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

class MeteoCommunautaireRoleAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = MeteoCommunautaireRole.objects.all().order_by('role_id')
    serializer_class_read=MeteoCommunautaireRoleSerializer
    serializer_class_write = InsertMeteoCommunautaireRoleSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    pagination_class=CustomPagination 

    filterset_fields = [
        'role_code',
        'role_group',
        'escalation_level',
        'is_active'
    ]
