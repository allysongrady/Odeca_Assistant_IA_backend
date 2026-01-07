from .models import cafe_region
from .serialisers import *
from rest_framework import viewsets
# from django_filters.rest_framework import DjangoFilterBackend

class cafe_regionAPIView(viewsets.ModelViewSet):
    queryset = cafe_region.objects.all().order_by('REGION_DESCR')
    serializer_class= cafe_regionSerializers
    # serializer_class_read=jointurecafe_regionSerializers
    
    # def get_serializer_class(self):
    #     if self.request.method in ['GET', 'HEAD']:
    #         return self.serializer_class_read
    #     return self.serializer_class_write
  