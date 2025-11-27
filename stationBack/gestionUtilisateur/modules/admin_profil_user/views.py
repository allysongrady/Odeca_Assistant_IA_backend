from .serialisers import admin_profil_userSerializers
from .models import admin_profil_user
from rest_framework import viewsets
class admin_profil_userAPIView(viewsets.ModelViewSet):
    queryset = admin_profil_user.objects.all().order_by('PROFIL_DESCR')
    serializer_class = admin_profil_userSerializers