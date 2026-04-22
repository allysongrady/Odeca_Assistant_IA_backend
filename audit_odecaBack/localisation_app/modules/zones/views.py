# from gestionUtilisateur.messageCustomize import *
from .serialisers import *
from django_filters.rest_framework import DjangoFilterBackend
from .models import *
from rest_framework import viewsets
from rest_framework.pagination import PageNumberPagination

# ===========================================
# CLASS DE PAGINATION
# ===========================================

class zonesAPIView(viewsets.ModelViewSet):
    queryset = syst_zones.objects.all().order_by('ZONE_NAME')
    serializer_class_read=zonesSerializers
    serializer_class_write = insertzonesSerializers
    filter_backends = [DjangoFilterBackend]  # Ajouter le filtre DjangoFilterBacken
    filterset_fields = ["COMMUNE_ID"]  # Champs de filtrage
    
    # FONCTION POUR DECALER ENTRE LES SERIALIZERS
    def get_serializer_class(self):
        if self.request.method in ['GET', 'HEAD']:
            return self.serializer_class_read
        return self.serializer_class_write

class zones_oldAPIView(viewsets.ModelViewSet):
    queryset = syst_zones_old.objects.all().order_by('ZONE_NAME')
    serializer_class_read=zones_oldSerializers
    serializer_class_write = insertzones_oldSerializers
    filter_backends = [DjangoFilterBackend]  # Ajouter le filtre DjangoFilterBacken
    filterset_fields = ["COMMUNE_ID"]  # Champs de filtrage
    
    # FONCTION POUR DECALER ENTRE LES SERIALIZERS
    def get_serializer_class(self):
        if self.request.method in ['GET', 'HEAD']:
            return self.serializer_class_read
        return self.serializer_class_write