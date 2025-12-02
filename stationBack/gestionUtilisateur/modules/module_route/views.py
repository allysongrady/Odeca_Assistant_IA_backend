
from .models import module_route
from mixin import DynamicExpandMixin,CustomPagination
from rest_flex_fields.views import FlexFieldsModelViewSet
from django_filters.rest_framework import DjangoFilterBackend as FB
from .serialisers import J_module_routeSerializers,I_module_routeSerializers
class module_routeAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = module_route.objects.all().order_by('-MODULE_ROUTE_ID')
    serializer_class_read =J_module_routeSerializers
    serializer_class_write=I_module_routeSerializers
    filter_backends = [FB]
    pagination_class=CustomPagination
    filterset_fields = ["MODULE_ID"]
    permit_list_expands = ['MODULE_ID']
    
