
from .serialisers import I_moduleSerializers
from .models import module
from rest_framework import viewsets

class moduleAPIView(viewsets.ModelViewSet):
    queryset = module.objects.all().order_by('-MODULE_ID')
    serializer_class = I_moduleSerializers
    
    
    