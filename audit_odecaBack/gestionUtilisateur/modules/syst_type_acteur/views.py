from .models import syst_type_acteur
from rest_framework import viewsets
from .serialisers import syst_type_acteurSerializers
class syst_type_acteurAPIView(viewsets.ModelViewSet):
    queryset = syst_type_acteur.objects.all()
    serializer_class = syst_type_acteurSerializers

