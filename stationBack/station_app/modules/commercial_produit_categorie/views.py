from datetime import date
from django.db.models import Max
from .models import commercial_produit_categorie
from .serialisers import I_commercial_produit_categorieSerializers,Station_societeSerializer
from rest_framework.exceptions import ValidationError
from rest_flex_fields.views import FlexFieldsModelViewSet
from mixin import DynamicExpandMixin,CustomPagination
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_framework.filters import SearchFilter as SF

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import commercial_produit_categorie

class commercial_produit_categorieAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = commercial_produit_categorie.objects.all().order_by('-id')
    serializer_class = I_commercial_produit_categorieSerializers
    pagination_class=CustomPagination
    filterset_fields = ["code_societe"]

    
        
