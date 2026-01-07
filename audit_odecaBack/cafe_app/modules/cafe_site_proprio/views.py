from .models import cafe_site_proprio
from .serialisers import cafe_site_proprioSerializers
from rest_framework import viewsets
class cafe_site_proprioAPIView(viewsets.ModelViewSet):
    queryset = cafe_site_proprio.objects.all().order_by('PROPRIETAIRE_SITE_DESCR')
    serializer_class=cafe_site_proprioSerializers
    

  