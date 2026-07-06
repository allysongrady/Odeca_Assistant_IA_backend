# views.py
from rest_flex_fields.views import FlexFieldsModelViewSet
from nyakiriza_app.modules.logistique_chauffeur.serialisers import LogistiqueChauffeurSerializer, insertLogistiqueChauffeurSerializers
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import logistique_chauffeur
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

class LogistiqueChauffeurAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = logistique_chauffeur.objects.all().order_by('nom')
    serializer_class_read = LogistiqueChauffeurSerializer
    serializer_class_write = insertLogistiqueChauffeurSerializers
    filter_backends = [DjangoFilterBackend, SearchFilter]
    pagination_class = CustomPagination
    search_fields = [
        'nom', 'telephone', 'email', 'numero_permis', 'adresse', 'categorie_permis'
    ]
    filterset_fields = [
        'actif',
        'categorie_permis',
    ]