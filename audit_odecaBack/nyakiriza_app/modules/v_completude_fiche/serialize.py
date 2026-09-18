from rest_flex_fields import FlexFieldsModelSerializer
from .models import VCompletudeFiche


class VCompletudeFicheSerializer(FlexFieldsModelSerializer):

    class Meta:
        model = VCompletudeFiche
        fields = "__all__"