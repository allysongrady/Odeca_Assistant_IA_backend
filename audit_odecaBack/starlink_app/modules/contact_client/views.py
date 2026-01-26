# views.py
from .models import ContactClient
from .serializers import ContactClientSerializer
from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters

class ContactClientAPIView(viewsets.ModelViewSet):
    queryset = ContactClient.objects.all().order_by('-DATE_INSERTION')
    serializer_class = ContactClientSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = [
        'NOM_CLIENT', 'CODE_CLIENT', 'NOM_CONTACT', 
        'PRENOM_CONTACT', 'SUJET_DEMANDE', 'CODE_DECLARANT'
    ]
    ordering_fields = [
        'DATE_RECEPTION', 'DATE_INSERTION', 'NOM_CLIENT', 
        'NOM_CONTACT', 'ID_ASTATUT_CONTACT'
    ]