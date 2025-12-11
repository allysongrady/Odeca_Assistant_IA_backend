from adrf import viewsets
from .models import SystFonction
from .serialisers import I_SystFonctionSerializer
from rest_flex_fields.views import FlexFieldsModelViewSet
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_framework.filters import SearchFilter as SF

class SystFonctionViewSet(FlexFieldsModelViewSet):
    queryset = SystFonction.objects.all().order_by('id')
    serializer_class = I_SystFonctionSerializer
    filter_backends = [FB, SF]
    filterset_fields = ['code_societe']