from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import equipements
# from ..type_equipements.serialisers import J_type_equipementsSerializer


class J_equipementsSerializer(FlexFieldsModelSerializer):
    # type_equipements_id = serializers.PrimaryKeyRelatedField(read_only=True)


    class Meta:
        model = equipements
        fields = '__all__'
        expandable_fields = {
            # 'type_equipements_id': J_type_equipementsSerializer,
        
        }

class I_equipementsSerializer(serializers.ModelSerializer):
    class Meta:
        model = equipements
        fields = '__all__'
