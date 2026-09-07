from rest_flex_fields import FlexFieldsModelSerializer

from .models import starlink_type_mouvement


class I_starlink_type_mouvementSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = starlink_type_mouvement
        fields = '__all__'
