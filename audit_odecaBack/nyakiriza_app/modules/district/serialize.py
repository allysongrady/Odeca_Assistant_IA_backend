from nyakiriza_app.modules.province.serialize import ProvinceSerializer
from rest_flex_fields import FlexFieldsModelSerializer
from .models import District


class DistrictSerializer(FlexFieldsModelSerializer):

    class Meta:
        model = District
        fields = "__all__"
        expandable_fields = {
            "province_id": (
                ProvinceSerializer,
                {"source": "province_id"},
            )
        }