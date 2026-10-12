from rest_flex_fields import FlexFieldsModelSerializer
from .models import RefDecisionAcceptation

class RefDecisionAcceptationSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = RefDecisionAcceptation
        fields = "__all__"