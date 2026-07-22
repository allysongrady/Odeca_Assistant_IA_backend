from rest_flex_fields.serializers import FlexFieldsModelSerializer

from gestionUtilisateur.modules.admin_user.serialisers import I_AdminUserSerializer2
from .models import StarlinkConversionProspect


class StarlinkConversionProspectSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = StarlinkConversionProspect
        fields = "__all__"
        read_only_fields = ("id", "date_conversion", "created_at")
        expandable_fields = {
            "client_id": I_AdminUserSerializer2,
            "user_id": I_AdminUserSerializer2,
        }


class InsertStarlinkConversionProspectSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = StarlinkConversionProspect
        fields = "__all__"
        read_only_fields = ("id", "date_conversion", "created_at")
        expandable_fields = {
            "client_id": I_AdminUserSerializer2,
            "user_id": I_AdminUserSerializer2,
        }
