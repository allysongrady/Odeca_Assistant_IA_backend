from rest_framework import viewsets
from django_filters import rest_framework as filters
from .models import StarlinkClient
from .serialisers import StarlinkClientSerializer

class StarlinkClientFilter(filters.FilterSet):
    nom = filters.CharFilter(lookup_expr='icontains')
    email = filters.CharFilter(lookup_expr='icontains')
    telephone = filters.CharFilter(lookup_expr='icontains')
    type_client = filters.NumberFilter()
    
    class Meta:
        model = StarlinkClient
        fields = ['nom', 'email', 'telephone', 'type_client']

class StarlinkClientAPIView(viewsets.ModelViewSet):
    queryset = StarlinkClient.objects.all()
    serializer_class = StarlinkClientSerializer
    filterset_class = StarlinkClientFilter
    
    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.select_related('type_client').order_by('id')