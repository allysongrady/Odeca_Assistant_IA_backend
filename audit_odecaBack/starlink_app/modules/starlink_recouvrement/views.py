from django_filters.rest_framework import DjangoFilterBackend
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.filters import OrderingFilter, SearchFilter
from .models import StarlinkRecouvrement
from .serialisers import InsertStarlinkRecouvrementSerializer, StarlinkRecouvrementSerializer
from gestionUtilisateur.utils import DynamicExpandMixin


class StarlinkRecouvrementAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkRecouvrement.objects.all()
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = [
        'type_recouvrement_id',
        'client_id',
        'mois',
        'periode',
        'code',
        'date_paiement',
        'date_remboursement',
    ]
    search_fields = ['nom', 'mois', 'periode', 'code']
    ordering_fields = [
        'id',
        'nom',
        'mois',
        'periode',
        'montant_du',
        'montant_paye',
        'date_paiement',
        'montant_rembourse',
        'date_remboursement',
        'created_at',
    ]
    ordering = ['-created_at']
    permit_list_expands = ['type_recouvrement_id', 'client_id']

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return StarlinkRecouvrementSerializer
        return InsertStarlinkRecouvrementSerializer
