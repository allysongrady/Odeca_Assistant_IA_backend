from .models import test_user
from .serialisers import *
from rest_framework import viewsets
# from django_filters.rest_framework import DjangoFilterBackend

class test_userAPIView(viewsets.ModelViewSet):
    queryset = test_user.objects.all().order_by('nom')
    serializer_class= test_userSerializers
   