
from .models import module
from .serialisers import I_moduleSerializers
from adrf import viewsets
from rest_flex_fields.views import FlexFieldsModelViewSet
from mixin import CustomPagination

class moduleAPIView(viewsets.ModelViewSet):
    queryset = module.objects.all().order_by('-module_id')
    serializer_class = I_moduleSerializers
    pagination_class=CustomPagination

    def paginate_queryset(self, queryset):
        no_pagination = self.request.query_params.get('no_pagination', 'false').lower() == 'true'
        if no_pagination:
            return None
        return super().paginate_queryset(queryset)
    
    
    