
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from .models import MeteoDiffusionCanal

class MeteoDiffusionCanalSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoDiffusionCanal
        fields = "__all__"

class InsertMeteoDiffusionCanalSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoDiffusionCanal
        fields = "__all__"
