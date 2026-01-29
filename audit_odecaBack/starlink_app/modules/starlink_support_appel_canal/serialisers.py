from .models import starlink_support_appel_canal
from rest_flex_fields import FlexFieldsModelSerializer

class I_starlink_support_appel_canalSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = starlink_support_appel_canal
        fields = '__all__'