# from gestionUtilisateur.messageCustomize import *
from .models import *
from .serialisers import *
from rest_framework import viewsets

class provincesAPIView(viewsets.ModelViewSet):
    queryset = syst_provinces.objects.all().order_by('PROVINCE_NAME')
    serializer_class = provincesSerializers 
    

class provinces_oldAPIView(viewsets.ModelViewSet):
    queryset = syst_provinces_old.objects.all().order_by('PROVINCE_NAME')
    serializer_class = provinces_oldSerializers
    