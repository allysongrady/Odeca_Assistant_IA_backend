
from .serialisers import *
from .models import module_route
from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend as FB

class module_routeAPIView(viewsets.ModelViewSet):
    queryset = module_route.objects.all().order_by('-module_route_id')
    serializer_class_read =jointuremodule_routeSerializers
    serializer_class_write=module_routeSerializers
    filter_backends = [FB]
    filterset_fields = ["module_id"] 
    
    # ===========================================
    # FONCTION POUR DECALER ENTRE LES SERIALIZERS
    # ===========================================
    def get_serializer_class(self):
        if self.request.method in ['GET', 'HEAD']:
            return self.serializer_class_read
        return self.serializer_class_write  