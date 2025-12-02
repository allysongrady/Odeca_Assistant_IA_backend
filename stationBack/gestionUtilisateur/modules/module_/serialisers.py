from rest_flex_fields.serializers import FlexFieldsModelSerializer
from .models import module

class I_moduleSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=module
        fields="__all__"