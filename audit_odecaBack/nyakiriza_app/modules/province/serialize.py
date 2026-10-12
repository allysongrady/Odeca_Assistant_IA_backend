from rest_flex_fields import FlexFieldsModelSerializer
from .models import Province


class ProvinceSerializer(FlexFieldsModelSerializer):

    class Meta:
        model = Province
        fields = "__all__"