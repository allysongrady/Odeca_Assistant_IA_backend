from rest_framework import viewsets
from .models import SystFonction
from .serialisers import I_SystFonctionSerializer

class SystFonctionViewSet(viewsets.ModelViewSet):
    queryset = SystFonction.objects.all().order_by('id')
    serializer_class = I_SystFonctionSerializer