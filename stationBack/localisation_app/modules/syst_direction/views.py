from rest_framework import viewsets
from .models import SystDirection
from .serialisers import I_SystDirectionSerializer

class SystDirectionViewSet(viewsets.ModelViewSet):
    queryset = SystDirection.objects.all().order_by('direction_id')
    serializer_class = I_SystDirectionSerializer