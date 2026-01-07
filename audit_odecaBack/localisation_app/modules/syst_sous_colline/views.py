# from gestionUtilisateur.messageCustomize import *
from .serialisers import *
from django_filters.rest_framework import DjangoFilterBackend
from .models import syst_sous_colline
from rest_framework import viewsets
from rest_framework.pagination import PageNumberPagination

# ===========================================
# CLASS DE PAGINATION
# ===========================================

class syst_sous_collineAPIView(viewsets.ModelViewSet):
    queryset = syst_sous_colline.objects.all().order_by('SOUS_COLLINE')
    serializer_class_read=syst_sous_collineSerializers
    serializer_class_write = insertsyst_sous_collineSerializers
    filter_backends = [DjangoFilterBackend]  # Ajouter le filtre DjangoFilterBacken
    filterset_fields = ["COLLINE_ID"]  # Champs de filtrage
    
    # FONCTION POUR DECALER ENTRE LES SERIALIZERS
    def get_serializer_class(self):
        if self.request.method in ['GET', 'HEAD']:
            return self.serializer_class_read
        return self.serializer_class_write