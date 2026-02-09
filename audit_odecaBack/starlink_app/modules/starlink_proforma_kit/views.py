from rest_framework import viewsets
from .models import starlink_proforma_kit
from .serializers import StarlinkProformaKitSerializer


class StarlinkProformaKitViewSet(viewsets.ModelViewSet):
    queryset = starlink_proforma_kit.objects.all().order_by('-date_insertion')
    serializer_class = StarlinkProformaKitSerializer
    filterset_fields = [
        'id_proforma_kit',
        'id_proformat_client',
        'kit_id',
        'quantite'
    ]
    search_fields = ['id_proforma_kit']
    ordering_fields = [
        'id_proforma_kit',
        'quantite',
        'date_insertion'
    ]
