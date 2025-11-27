from .models import SystDirectionService
from .serialisers import (
    I_SystDirectionService_Serializer,
    J_SystDirectionService_Serializer
)
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_framework import viewsets

class SystDirectionServiceAPIView(viewsets.ModelViewSet):
    queryset = SystDirectionService.objects.all().order_by('id_service')
    serializer_class_read = J_SystDirectionService_Serializer
    serializer_class_write = I_SystDirectionService_Serializer
    filter_backends = [FB]
    filterset_fields = ["direction_id"]

    def get_serializer_class(self):
        if self.request.method in ['GET', 'HEAD']:
            return self.serializer_class_read
        return self.serializer_class_write
