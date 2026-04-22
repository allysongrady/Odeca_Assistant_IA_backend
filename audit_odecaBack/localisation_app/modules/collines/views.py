# from gestionUtilisateur.messageCustomize import *
from .models import *
from django_filters.rest_framework import DjangoFilterBackend
from localisation_app.modules.collines.serialisers import *
from rest_framework import viewsets
from rest_framework.pagination import PageNumberPagination

# ===========================================
# CLASS DE PAGINATION
# ===========================================

class collinesAPIView(viewsets.ModelViewSet):
    queryset = syst_collines.objects.all().order_by('COLLINE_NAME')
    serializer_class_read=collinesSerializers
    serializer_class_write = insertcollinesSerializers
    filter_backends = [DjangoFilterBackend]  # Ajouter le filtre DjangoFilterBackend
   
    filterset_fields = ["ZONE_ID"]  # Champs de filtrage
    
    # FONCTION POUR DECALER ENTRE LES SERIALIZERS
    def get_serializer_class(self):
        if self.request.method in ['GET', 'HEAD']:
            return self.serializer_class_read
        return self.serializer_class_write

class collines_oldAPIView(viewsets.ModelViewSet):
    queryset = syst_collines_old.objects.all().order_by('COLLINE_NAME')
    serializer_class_read=collines_oldSerializers
    serializer_class_write = insertcollines_oldSerializers
    filter_backends = [DjangoFilterBackend]  # Ajouter le filtre DjangoFilterBackend
   
    filterset_fields = ["ZONE_ID"]  # Champs de filtrage
    
    # FONCTION POUR DECALER ENTRE LES SERIALIZERS
    def get_serializer_class(self):
        if self.request.method in ['GET', 'HEAD']:
            return self.serializer_class_read
        return self.serializer_class_write