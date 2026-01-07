from .serialisers import I_admin_profil_userSerializers
from rest_flex_fields.views import FlexFieldsModelViewSet
from .models import admin_profil_user
class admin_profil_userAPIView(FlexFieldsModelViewSet):
    queryset = admin_profil_user.objects.all().order_by('profil_id')
    serializer_class = I_admin_profil_userSerializers
    filterset_fields = ['code_societe']