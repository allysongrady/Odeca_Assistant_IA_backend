
from .models import module
from .serialisers import I_moduleSerializers
from mixin import DynamicExpandMixin,CustomPagination
from rest_flex_fields.views import FlexFieldsModelViewSet

class moduleAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = module.objects.all().order_by('-module_id')
    serializer_class = I_moduleSerializers
    pagination_class=CustomPagination

    
    
    