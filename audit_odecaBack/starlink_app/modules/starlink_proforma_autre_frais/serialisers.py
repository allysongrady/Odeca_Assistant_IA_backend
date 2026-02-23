from rest_framework import serializers

from rest_flex_fields.serializers import FlexFieldsModelSerializer
from starlink_app.modules.starlink_autre_frais.serialisers import I_StarlinkAutreFraisSerializer
from starlink_app.modules.starlink_proforma_client.serializers import StarlinkTypeKitExpandSerializer
from .models import StarlinkProformaAutreFrais


class J_StarlinkProformaAutreFraisSerializer(FlexFieldsModelSerializer):
    id_proformat_client=serializers.PrimaryKeyRelatedField(read_only=True) 
    autre_frais_id=serializers.PrimaryKeyRelatedField(read_only=True) 

    class Meta:
        model = StarlinkProformaAutreFrais
        fields = "__all__"
        expandable_fields = {
            'id_proformat_client': StarlinkTypeKitExpandSerializer,
            'autre_frais_id': I_StarlinkAutreFraisSerializer,
            }
class I_StarlinkProformaAutreFraisSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = StarlinkProformaAutreFrais
        fields = "__all__"