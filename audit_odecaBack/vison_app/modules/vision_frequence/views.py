from .models import vision_frequence
from .serialisers import vision_frequenceSerializers
from rest_framework import viewsets

class vision_frequenceViewSet(viewsets.ModelViewSet):
    queryset = vision_frequence.objects.all().order_by('id')
    serializer_class = vision_frequenceSerializers
