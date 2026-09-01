from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import starlink_facture_kit
from ..starlink_type_kit.serialisers import StarlinkTypeKitSerializer


class I_starlink_facture_kitSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_facture_kit
        fields = '__all__'


class J_starlink_facture_kitSerializer(FlexFieldsModelSerializer):
    kit = serializers.SerializerMethodField()

    class Meta:
        model = starlink_facture_kit
        fields = ['id_facture_kit', 'facture_id', 'kit_id', 'quantite', 'date_insertion', 'kit']
        expandable_fields = {
            'kit': (StarlinkTypeKitSerializer, {'source': 'kit_id'})
        }

    def get_kit(self, obj):
        """Récupère les détails du kit si expand=kit est demandé"""
        if 'kit' in self.expanded_fields:
            from ..starlink_type_kit.models import StarlinkTypeKit
            try:
                kit = StarlinkTypeKit.objects.get(id=obj.kit_id)
                return StarlinkTypeKitSerializer(kit).data
            except StarlinkTypeKit.DoesNotExist:
                return None
        return None
