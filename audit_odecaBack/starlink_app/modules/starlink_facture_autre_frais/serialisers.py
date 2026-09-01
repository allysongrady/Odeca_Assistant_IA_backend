from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import starlink_facture_autre_frais
from ..starlink_autre_frais.serialisers import I_StarlinkAutreFraisSerializer


class I_starlink_facture_autre_fraisSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_facture_autre_frais
        fields = '__all__'


class J_starlink_facture_autre_fraisSerializer(FlexFieldsModelSerializer):
    autre_frais = serializers.SerializerMethodField()

    class Meta:
        model = starlink_facture_autre_frais
        fields = ['id', 'autre_frais_id', 'facture_id', 'montant', 'autre_frais']
        expandable_fields = {
            'autre_frais': (I_StarlinkAutreFraisSerializer, {'source': 'autre_frais_id'})
        }

    def get_autre_frais(self, obj):
        """Récupère les détails des autres frais si expand=autre_frais est demandé"""
        if 'autre_frais' in self.expanded_fields:
            from ..starlink_autre_frais.models import StarlinkAutreFrais
            try:
                frais = StarlinkAutreFrais.objects.get(autre_frais_id=obj.autre_frais_id)
                return I_StarlinkAutreFraisSerializer(frais).data
            except StarlinkAutreFrais.DoesNotExist:
                return None
        return None
