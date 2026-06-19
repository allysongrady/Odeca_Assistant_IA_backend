from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination
from .models import StarlinkClientKitAbonnement
from .serialisers import StarlinkClientKitAbonnementSerializer, InsertStarlinkClientKitAbonnementSerializer
from .filters import StarlinkClientKitAbonnementFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from gestionUtilisateur.utils import DynamicExpandMixin

class StarlinkClientKitAbonnementAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkClientKitAbonnement.objects.all().order_by('id')
    serializer_class = StarlinkClientKitAbonnementSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = StarlinkClientKitAbonnementFilter
    pagination_class = CustomPagination
    search_fields = ['code_client','service_line','site','type_kit__nom','type_kit__image','type_abonnement__description','client_id__nom','client_id__type_client__description','client_id__telephone','client_id__email','client_id__code','gestionnaire_id__description','kit_number','device_id']
    ordering_fields = ['id', 'date_insertion', 'statut']
    permit_list_expands = [
        'type_kit',
        'type_abonnement',
        'client_id',
        'client_id.type_client',
        'gestionnaire_id',
        'gestionnaire_id.user_id',
        'gestionnaire_id.user_id.profil_id',
    ]
    
    def get_serializer_class(self):
        if self.request.method in ['POST', 'PUT', 'PATCH']:
            return InsertStarlinkClientKitAbonnementSerializer
        return StarlinkClientKitAbonnementSerializer