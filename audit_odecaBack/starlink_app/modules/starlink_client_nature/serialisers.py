from .models import starlink_client_nature
from rest_flex_fields import FlexFieldsModelSerializer

class I_starlink_client_natureSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = starlink_client_nature
        fields = '__all__'