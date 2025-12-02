
from .serialisers import *
from .models import module_route
from adrf import viewsets
from django_filters.rest_framework import DjangoFilterBackend as FB

class module_routeAPIView(viewsets.ModelViewSet):
    queryset = module_route.objects.all().order_by('-MODULE_ROUTE_ID')
    serializer_class_read =J_module_routeSerializers
    serializer_class_write=I_moduleSerializers
    filter_backends = [FB]
    filterset_fields = ["MODULE_ID"] 
