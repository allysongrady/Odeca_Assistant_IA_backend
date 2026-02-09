from rest_framework import viewsets
from .models import starlink_proforma_abonnement
from .serializers import StarlinkProformaAbonnementSerializer


class StarlinkProformaAbonnementViewSet(viewsets.ModelViewSet):
    queryset = starlink_proforma_abonnement.objects.all().order_by('-date_insertion')
    serializer_class = StarlinkProformaAbonnementSerializer
    filterset_fields = [
        'id_proforma_abonnement',
        'id_proformat_client',
        'abonnement_id',
        'quantite',
        'periode'
    ]
    search_fields = ['id_proforma_abonnement']
    ordering_fields = [
        'id_proforma_abonnement',
        'periode',
        'date_debut',
        'date_fin',
        'date_insertion'
    ]
