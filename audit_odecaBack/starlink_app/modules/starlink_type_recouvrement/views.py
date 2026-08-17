from django_filters.rest_framework import DjangoFilterBackend
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.filters import OrderingFilter, SearchFilter
from .models import StarlinkTypeRecouvrement
from .serialisers import StarlinkTypeRecouvrementSerializer
from gestionUtilisateur.utils import DynamicExpandMixin


class StarlinkTypeRecouvrementAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkTypeRecouvrement.objects.all().order_by('libelle')
    serializer_class = StarlinkTypeRecouvrementSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ['libelle']
    ordering_fields = ['id', 'libelle']
    ordering = ['libelle']
