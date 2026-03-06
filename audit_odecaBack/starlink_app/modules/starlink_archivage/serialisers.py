from rest_framework import serializers
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from ..starlink_client.serialisers import J_StarlinkClientSerializer
from .models import starlink_archivage
from gestionUtilisateur.modules.admin_user.serialisers import I_AdminUserSerializer2
from starlink_app.modules.starlink_achivage_type_document.serialisers import starlink_achivage_type_documentSerializer

class J_starlink_archivageSerializer(FlexFieldsModelSerializer):
    user_id = serializers.PrimaryKeyRelatedField(read_only=True)
    id_type_doc = serializers.PrimaryKeyRelatedField(read_only=True)
    client_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = starlink_archivage
        fields = "__all__"
        expandable_fields = {
            "user_id": I_AdminUserSerializer2,
            "id_type_doc": starlink_achivage_type_documentSerializer,
            'client_id': J_StarlinkClientSerializer,
        }


class I_starlink_archivageSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = starlink_archivage
        fields = "__all__"
