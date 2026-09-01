from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import starlink_facture_extension
from ..starlink_extension_materiels.serialisers import I_StarlinkExtensionMaterielsSerializer


class I_starlink_facture_extensionSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_facture_extension
        fields = '__all__'


class J_starlink_facture_extensionSerializer(FlexFieldsModelSerializer):
    materiel = serializers.SerializerMethodField()

    class Meta:
        model = starlink_facture_extension
        fields = ['id', 'materiel_id', 'facture_id', 'montant', 'quantite', 'materiel']
        expandable_fields = {
            'materiel': (I_StarlinkExtensionMaterielsSerializer, {'source': 'materiel_id'})
        }

    def get_materiel(self, obj):
        """Récupère les détails du matériel si expand=materiel est demandé"""
        if 'materiel' in self.expanded_fields:
            from ..starlink_extension_materiels.models import StarlinkExtensionMateriels
            try:
                materiel = StarlinkExtensionMateriels.objects.get(materiel_id=obj.materiel_id)
                return I_StarlinkExtensionMaterielsSerializer(materiel).data
            except StarlinkExtensionMateriels.DoesNotExist:
                return None
        return None
