# from gestionUtilisateur.messageCustomize import *
from .models import syst_provinces
from .serialisers import provincesSerializers
from rest_framework import viewsets

class provincesAPIView(viewsets.ModelViewSet):
    queryset = syst_provinces.objects.all().order_by('PROVINCE_NAME')
    serializer_class = provincesSerializers 
    