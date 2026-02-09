from rest_framework import viewsets
from .models import starlink_proforma_accessoire
from .serializers import StarlinkProformaAccessoireSerializer


class StarlinkProformaAccessoireViewSet(viewsets.ModelViewSet):
    queryset = starlink_proforma_accessoire.objects.all().order_by('-date_insertion')
    serializer_class = StarlinkProformaAccessoireSerializer
    filterset_fields = [
        'id_proforma_accessoire',
        'id_proformat_client',
        'accessoire_id',
        'quantite'
    ]
    search_fields = ['id_proforma_accessoire']
    ordering_fields = [
        'id_proforma_accessoire',
        'quantite',
        'date_insertion'
    ]
