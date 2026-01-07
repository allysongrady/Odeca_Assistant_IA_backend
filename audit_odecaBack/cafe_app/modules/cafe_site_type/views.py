from .models import cafe_site_type
from .serialisers import cafe_site_typeSerializers
from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend

class cafe_site_typeAPIView(viewsets.ModelViewSet):
    queryset = cafe_site_type.objects.all().order_by('TYPE_SITE_DESCR')
    serializer_class=cafe_site_typeSerializers
  