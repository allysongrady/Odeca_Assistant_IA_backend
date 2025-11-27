from .serialisers import zonesSerializers,insertzonesSerializers
from django_filters.rest_framework import DjangoFilterBackend
from .models import syst_zones
from rest_framework import viewsets
from rest_framework.pagination import PageNumberPagination

# ===========================================
# CLASS DE PAGINATION
# ===========================================

class zonesAPIView(viewsets.ModelViewSet):
    queryset = syst_zones.objects.all().order_by('ZONE_NAME')
    serializer_class_read=zonesSerializers
    serializer_class_write = insertzonesSerializers
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["COMMUNE_ID"]
    
    def get_serializer_class(self):
        if self.request.method in ['GET', 'HEAD']:
            return self.serializer_class_read
        return self.serializer_class_write