# from gestionUtilisateur.messageCustomize import *
from .models import syst_communes
from .serialisers import communesSerializers,insertcommunesSerializers , exclure_communesSerializers
from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.views import APIView



# ===========================================
# CLASS DE PAGINATION
# ===========================================


class communesAPIView(viewsets.ModelViewSet):
    queryset = syst_communes.objects.all().order_by('COMMUNE_NAME')
    serializer_class_read=communesSerializers
    serializer_class_write = insertcommunesSerializers
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["PROVINCE_ID"]
    
    # FONCTION POUR DECALER ENTRE LES SERIALIZERS
    def get_serializer_class(self):
        if self.request.method in ['GET', 'HEAD']:
            return self.serializer_class_read
        return self.serializer_class_write


@api_view(['GET'])
def exclude_polygons(request):
    communes = syst_communes.objects.all().order_by('COMMUNE_NAME')
    serializer = exclure_communesSerializers(communes, many=True)
    return Response(serializer.data, status=200)

