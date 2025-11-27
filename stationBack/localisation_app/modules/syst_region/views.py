from .models import syst_region
from .serialisers import syst_regionSerializers
from rest_framework import viewsets
from rest_framework.filters import SearchFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.pagination import PageNumberPagination
class CustomPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'

class syst_regionAPIView(viewsets.ReadOnlyModelViewSet):
    queryset = syst_region.objects.all().order_by('-region_id')
    serializer_class = syst_regionSerializers 

    def paginate_queryset(self, queryset):
        if self.request.query_params.get('no_pagination', 'false').lower() == 'true':
            return None
        return super().paginate_queryset(queryset)
    