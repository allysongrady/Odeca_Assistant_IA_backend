
from .models import module
from .serialisers import I_moduleSerializers
from adrf import viewsets
from rest_flex_fields.views import FlexFieldsModelViewSet

class moduleAPIView(viewsets.ModelViewSet):
    queryset = module.objects.all().order_by('-module_id')
    serializer_class = I_moduleSerializers
    
    
    