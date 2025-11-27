from .models import syst_district
from .serialisers import syst_districtSerializers
from rest_framework import viewsets
from rest_framework.pagination import PageNumberPagination
from rest_framework.filters import SearchFilter
from django_filters.rest_framework import DjangoFilterBackend
class CustomPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size' 

class syst_districtAPIView(viewsets.ReadOnlyModelViewSet):
    queryset = syst_district.objects.all().order_by('-district_id')
    serializer_class = syst_districtSerializers 
    # pagination_class=CustomPagination 
    filter_backends = [DjangoFilterBackend,SearchFilter]
    filterset_fields = ["district_id","sous_prefecture__sous_prefecture_id"]

    def paginate_queryset(self, queryset):
        if self.request.query_params.get('no_pagination', 'false').lower() == 'true':
            return None
        return super().paginate_queryset(queryset)