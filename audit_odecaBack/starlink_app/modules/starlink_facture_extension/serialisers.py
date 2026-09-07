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
        fields = ['id', 'materiel_id', 'facture_id', 'montant', 'quantite', 'puissance', 'materiel']
        expandable_fields = {
            'materiel': (I_StarlinkExtensionMaterielsSerializer, {'source': 'materiel_instance'})
        }

    def get_materiel(self, obj):
        """Récupère les détails du matériel si expand=materiel est demandé"""
        if 'materiel' in self.expanded_fields:
            materiel = obj.materiel_instance
            if materiel is not None:
                return I_StarlinkExtensionMaterielsSerializer(materiel).data
            return None
        return None
