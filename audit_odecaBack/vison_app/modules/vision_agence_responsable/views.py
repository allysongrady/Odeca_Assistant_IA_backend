from .models import vision_agence_responsable
from .serialisers import vision_agence_responsableSerializers
from rest_framework import viewsets

class vision_agence_responsableViewSet(viewsets.ModelViewSet):
    queryset = vision_agence_responsable.objects.all().order_by('id')
    serializer_class = vision_agence_responsableSerializers
