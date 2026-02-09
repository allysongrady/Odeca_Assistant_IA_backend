from rest_framework import viewsets
from .models import vision_realisation_statut
from .serialisers import vision_realisation_statutSerializer


class vision_realisation_statutViewSet(viewsets.ModelViewSet):
    queryset = vision_realisation_statut.objects.all()
    serializer_class = vision_realisation_statutSerializer
    filterset_fields = ['id', 'description', 'niveau']
    search_fields = ['description', 'niveau']
    ordering_fields = ['id', 'description', 'niveau']
