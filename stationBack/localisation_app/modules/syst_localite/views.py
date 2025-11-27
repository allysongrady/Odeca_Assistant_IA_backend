from .models import syst_localite
from .serialisers import syst_localiteSerializers
from rest_framework import viewsets
from rest_framework.filters import SearchFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.pagination import PageNumberPagination

class CustomPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'

class syst_localiteAPIView(viewsets.ReadOnlyModelViewSet):
    queryset = syst_localite.objects.all().order_by('-localite_id')
    serializer_class = syst_localiteSerializers 
    # pagination_class=CustomPagination 
    filter_backends = [DjangoFilterBackend,SearchFilter]
    filterset_fields = ["district__district_id"]

    def paginate_queryset(self, queryset):
        if self.request.query_params.get('no_pagination', 'false').lower() == 'true':
            return None
        return super().paginate_queryset(queryset)
    