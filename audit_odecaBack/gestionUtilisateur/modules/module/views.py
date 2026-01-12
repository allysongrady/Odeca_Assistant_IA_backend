
from .serialisers import moduleSerializers
from .models import module
from rest_framework import viewsets

class moduleAPIView(viewsets.ModelViewSet):
    queryset = module.objects.all().order_by('-module_id')
    serializer_class = moduleSerializers
    
    
    