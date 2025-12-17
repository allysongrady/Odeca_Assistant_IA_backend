
from .models import module_route
from mixin import DynamicExpandMixin
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import J_module_routeSerializers,I_module_routeSerializers
class module_routeAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = module_route.objects.all().order_by('-module_route_id')
    serializer_class_read =J_module_routeSerializers
    serializer_class_write=I_module_routeSerializers
    filterset_fields = ["module_id"]
    permit_list_expands = ['module_id']