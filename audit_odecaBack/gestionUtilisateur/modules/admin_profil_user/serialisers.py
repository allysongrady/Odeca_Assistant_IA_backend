from .models import admin_profil_user
from rest_flex_fields import FlexFieldsModelSerializer
class I_admin_profil_userSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=admin_profil_user
        fields="__all__"