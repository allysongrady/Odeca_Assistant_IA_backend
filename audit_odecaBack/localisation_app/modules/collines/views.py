# from gestionUtilisateur.messageCustomize import *
from .models import syst_collines
from django_filters.rest_framework import DjangoFilterBackend
from localisation_app.modules.collines.serialisers import collinesSerializers,insertcollinesSerializers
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