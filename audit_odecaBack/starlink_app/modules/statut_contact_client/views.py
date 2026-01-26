# views.py
from .models import StatutContactClient
from .serialisers import StatutContactClientSerializer
from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters

class StatutContactClientAPIView(viewsets.ModelViewSet):
    queryset = StatutContactClient.objects.all().order_by('DESC_STATUT_CONTACT')
    serializer_class = StatutContactClientSerializer
    filter_backends = [DjangoFilterBackend]
    search_fields = ['DESC_STATUT_CONTACT']