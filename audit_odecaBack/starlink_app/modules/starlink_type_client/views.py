from rest_framework import viewsets
from django_filters import rest_framework as filters
from .models import StarlinkTypeClient
from .serialisers import StarlinkTypeClientSerializer

class StarlinkTypeClientFilter(filters.FilterSet):
    description = filters.CharFilter(lookup_expr='icontains')
    
    class Meta:
        model = StarlinkTypeClient
        fields = ['description']

class StarlinkTypeClientAPIView(viewsets.ModelViewSet):
    queryset = StarlinkTypeClient.objects.all()
    serializer_class = StarlinkTypeClientSerializer
    filterset_class = StarlinkTypeClientFilter
    
    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.order_by('id')