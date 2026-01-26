from .models import TypeClient
from .serialisers import TypeClientSerializer
from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend

class TypeClientAPIView(viewsets.ModelViewSet):
    queryset = TypeClient.objects.all().order_by('DESC_TYPE_CLIENT')
    serializer_class=TypeClientSerializer
    filter_backends = [DjangoFilterBackend]