
from .models import module_route
from mixin import DynamicExpandMixin,CustomPagination
from rest_flex_fields.views import FlexFieldsModelViewSet
from django_filters.rest_framework import DjangoFilterBackend as FB
from .serialisers import J_module_routeSerializers,I_module_routeSerializers
from adrf import viewsets
from rest_framework.viewsets import ModelViewSet
# class module_routeAPIView(DynamicExpandMixin,viewsets.ModelViewSet):
class module_routeAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = module_route.objects.all().order_by('-module_route_id')
    serializer_class_read =J_module_routeSerializers
    serializer_class_write=I_module_routeSerializers
    filter_backends = [FB]
    pagination_class=CustomPagination
    filterset_fields = ["module_id"]
    permit_list_expands = ['module_id']
    
