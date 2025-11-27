from .serialisers import countriesSerializers
from rest_framework import viewsets
from .models import countries
class countriesAPIView(viewsets.ModelViewSet):
    queryset = countries.objects.all().order_by('-COUNTRY_ID')
    serializer_class=countriesSerializers