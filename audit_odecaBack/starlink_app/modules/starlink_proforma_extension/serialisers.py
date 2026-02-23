from rest_framework import serializers

from starlink_app.modules.starlink_extension_materiels.serialisers import I_StarlinkExtensionMaterielsSerializer
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from starlink_app.modules.starlink_proforma_client.serializers import StarlinkTypeKitExpandSerializer
from .models import StarlinkProformaExtension


class J_StarlinkProformaExtensionSerializer(FlexFieldsModelSerializer):
    id_proformat_client=serializers.PrimaryKeyRelatedField(read_only=True) 
    materiel_id=serializers.PrimaryKeyRelatedField(read_only=True) 

    class Meta:
        model = StarlinkProformaExtension
        fields = "__all__"
        expandable_fields = {
            'id_proformat_client': StarlinkTypeKitExpandSerializer,
            'materiel_id': I_StarlinkExtensionMaterielsSerializer,
            }
class I_StarlinkProformaExtensionSerializer (FlexFieldsModelSerializer):
    class Meta:
        model = StarlinkProformaExtension
        fields = "__all__"