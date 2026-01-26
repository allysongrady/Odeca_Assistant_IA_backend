# views.py
from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import ContactClient
from .serializers import ContactClientSerializer, insertContactClientSerializers
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

class ContactClientAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = ContactClient.objects.all().order_by('-DATE_INSERTION')
    serializer_class_read=ContactClientSerializer
    serializer_class_write = insertContactClientSerializers
    filter_backends = [DjangoFilterBackend, SearchFilter]
    pagination_class=CustomPagination 
    search_fields = [
        'NOM_CLIENT', 'CODE_CLIENT', 'NOM_CONTACT', 
        'PRENOM_CONTACT', 'SUJET_DEMANDE', 'CODE_DECLARANT'
    ]
    filterset_fields = [
        'CODE_CLIENT',
        'TYPE_CLIENT',
        'ID_STATUT_CONTACT',
    ]
    permit_list_expands = [
        'TYPE_CLIENT',
        'ID_STATUT_CONTACT'
    ]