
from .models import module
from .serialisers import I_moduleSerializers
from adrf import viewsets
from rest_flex_fields.views import FlexFieldsModelViewSet

class moduleAPIView(viewsets.ModelViewSet):
    queryset = module.objects.all().order_by('-module_id')
    serializer_class = I_moduleSerializers
    
    def get_serializer_class(self):
        if hasattr(self, 'serializer_class_read') and hasattr(self, 'serializer_class_write'):
            if self.request.method in ['GET', 'HEAD']:
                return self.serializer_class_read
            return self.serializer_class_write
        return super().get_serializer_class()

    def paginate_queryset(self, queryset):
        no_pagination = self.request.query_params.get('no_pagination', 'false').lower() == 'true'
        if no_pagination:
            return None
        return super().paginate_queryset(queryset)
    
    
    