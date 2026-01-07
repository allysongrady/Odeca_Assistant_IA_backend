from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_framework.pagination import PageNumberPagination
from .models import *
from .serialisers import *

class CustomPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'

class CafeiculteurChampsAPIView(viewsets.ModelViewSet):
    queryset = CafeiculteurChamps.objects.all().order_by('-CAFEICULTEUR_CHAMPS_ID')
    serializer_class_read = j_CafeiculteurChamps_Serializers
    serializer_class_write = i_CafeiculteurChamps_Serializers
    pagination_class = CustomPagination 
    filter_backends = [FB]
    filterset_fields = ["CAFEICULTEUR_ID"]
    
    def get_serializer_class(self):
        if self.request.method in ['GET', 'HEAD']:
            return self.serializer_class_read
        return self.serializer_class_write 
    
    def paginate_queryset(self, queryset):
        if self.request.query_params.get('no_pagination', 'false').lower() == 'true':
            return None
        return super().paginate_queryset(queryset)

