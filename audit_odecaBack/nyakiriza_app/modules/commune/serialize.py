from nyakiriza_app.modules.district.serialize import DistrictSerializer
from rest_flex_fields import FlexFieldsModelSerializer
from .models import Commune


class CommuneSerializer(FlexFieldsModelSerializer):

    class Meta:
        model = Commune
        fields = "__all__"
        expandable_fields = {
            "district_id": (
                DistrictSerializer,
                {"source": "district_id"},
            )
        }