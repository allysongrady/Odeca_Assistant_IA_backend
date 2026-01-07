from .models import cafe_champs
from rest_framework import viewsets
from .serialisers import cafe_champsSerializers
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_framework.filters import SearchFilter as SF
from rest_framework.pagination import PageNumberPagination


class CustomPagination(PageNumberPagination):
    page_size = 8
    page_size_query_param = 'page_size'

class cafe_champsAPIView(viewsets.ModelViewSet):
    queryset = cafe_champs.objects.all().order_by('CHAMP_DESCR')
    serializer_class = cafe_champsSerializers
    filter_backends = [FB,SF]
    filterset_fields = ["CODE_CAFEICULTEUR"]
    pagination_class = CustomPagination
    search_fields = ['CHAMP_DESCR', 'CODE_CAFEICULTEUR', 'NOM_CAFEICULTEUR']

    def paginate_queryset(self, queryset):
        if self.request.query_params.get('no_pagination', 'false').lower() == 'true':
            return None
        return super().paginate_queryset(queryset)