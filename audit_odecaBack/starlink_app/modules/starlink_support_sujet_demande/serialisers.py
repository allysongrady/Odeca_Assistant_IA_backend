from .models import starlink_support_sujet_demande
from rest_flex_fields import FlexFieldsModelSerializer

class I_starlink_support_sujet_demandeSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = starlink_support_sujet_demande
        fields = '__all__'