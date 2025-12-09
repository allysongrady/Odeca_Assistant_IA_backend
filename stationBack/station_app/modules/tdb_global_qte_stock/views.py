from .serialisers import I_tdb_global_qte_stockSerializers
from rest_flex_fields.views import FlexFieldsModelViewSet
from .models import tdb_global_qte_stock
from rest_framework.exceptions import ValidationError

from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_framework.filters import SearchFilter as SF
from rest_framework import viewsets


class tdb_global_qte_stockAPIView(viewsets.ReadOnlyModelViewSet):
    queryset = tdb_global_qte_stock.objects.all().order_by('code_societe')
    serializer_class = I_tdb_global_qte_stockSerializers
    filter_backends = [FB,SF]
    filterset_fields = ['code_societe']

    
    def perform_create(self, serializer):
        code_societe = serializer.validated_data.get("code_societe")
        if tdb_global_qte_stock.objects.filter(code_societe__iexact=code_societe).exists():
            raise ValidationError({"detail": "Ce code_societe existe déjà dans le système.","status":"400"})
        serializer.save()