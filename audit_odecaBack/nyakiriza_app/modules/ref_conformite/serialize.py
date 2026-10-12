from rest_flex_fields import FlexFieldsModelSerializer
from .models import RefConformite

class RefConformiteSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = RefConformite
        fields = "__all__"