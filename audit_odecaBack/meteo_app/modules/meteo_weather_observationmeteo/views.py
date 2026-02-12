from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoWeatherStationObservation
from .serializers import J_MeteoWeatherStationObservationSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter
from rest_framework.permissions import IsAuthenticated


class MeteoWeatherStationObservationAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoWeatherStationObservation.objects.all().order_by('-id')
    serializer_class = J_MeteoWeatherStationObservationSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    pagination_class = CustomPagination
    permission_classes = [IsAuthenticated]

    filterset_fields = [
        'station_id',
        'qc_status',
        'alert_processed'
    ]
    
    permit_list_expands = [
        'station_id',
    ]
    
    search_fields = [
        'station_id',
    ]