# views.py
from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import ContactClientJson
from .serializers import ContactClientJsonSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

class ContactClientJsonAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = ContactClientJson.objects.all().order_by('-date_insertion')
    serializer_class = ContactClientJsonSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    pagination_class=CustomPagination 
    search_fields = [
        'data_json'
    ]
    filterset_fields = [
        'id_json',
        'traite',
        'date_insertion',
    ]
   