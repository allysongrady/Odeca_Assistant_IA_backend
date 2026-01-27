from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination
from .models import StarlinkClientKitAbonnement
from .serialisers import StarlinkClientKitAbonnementSerializer, InsertStarlinkClientKitAbonnementSerializer
from .filters import StarlinkClientKitAbonnementFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

class StarlinkClientKitAbonnementAPIView(FlexFieldsModelViewSet):
    queryset = StarlinkClientKitAbonnement.objects.all().order_by('id')
    serializer_class = StarlinkClientKitAbonnementSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_class = StarlinkClientKitAbonnementFilter
    pagination_class = CustomPagination
    search_fields = ['code_client', 'service_line', 'site', 'client_id__nom', 'client_id__prenom', 'client_id__email']
    permit_list_expands = [
        'type_kit',
        'type_abonnement',
        'client_id',
    ]
    
    def get_serializer_class(self):
        if self.request.method in ['POST', 'PUT', 'PATCH']:
            return InsertStarlinkClientKitAbonnementSerializer
        return StarlinkClientKitAbonnementSerializer