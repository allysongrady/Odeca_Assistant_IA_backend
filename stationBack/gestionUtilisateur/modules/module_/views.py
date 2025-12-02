
from .models import module
from .serialisers import I_moduleSerializers
from rest_flex_fields.views import FlexFieldsModelViewSet

class moduleAPIView(FlexFieldsModelViewSet):
    queryset = module.objects.all().order_by('-MODULE_ID')
    serializer_class = I_moduleSerializers
    
    
    