from rest_flex_fields import FlexFieldsModelSerializer

from .models import Stock
from nyakiriza_app.serialisers import TypeEquipementSerializer


class StockSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = Stock
        fields = "__all__"
        read_only_fields = ("created_at",)
        expandable_fields = {
            "type_equipement_id": TypeEquipementSerializer,
        }
