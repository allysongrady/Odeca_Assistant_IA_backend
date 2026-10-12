from rest_flex_fields import FlexFieldsModelSerializer
from .models import Installateur


class InstallateurSerializer(FlexFieldsModelSerializer):

    class Meta:
        model = Installateur
        fields = "__all__"