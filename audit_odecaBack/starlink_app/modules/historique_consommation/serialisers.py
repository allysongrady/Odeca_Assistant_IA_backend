from rest_framework import serializers
from .models import historique_consommation
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from ..starlink_client_kit_abonnement.models import StarlinkClientKitAbonnement
from ..starlink_client_kit_abonnement.serialisers import StarlinkClientKitAbonnementSerializer

class J_historique_consommationSerializer(FlexFieldsModelSerializer):
    sl = serializers.SerializerMethodField()
 
    class Meta:
        model = historique_consommation
        fields = '__all__'
        expandable_fields = {
            'sl': StarlinkClientKitAbonnementSerializer,
        }

    def get_sl(self, obj):
        request = self.context.get('request')
        expand = request.query_params.get('expand', '') if request else ''
        expands = {item.strip() for item in expand.split(',') if item.strip()}

        if 'sl' not in expands:
            return obj.sl

        abonnement = (
            StarlinkClientKitAbonnement.objects
            .filter(service_line=obj.sl)
            .order_by('-statut', '-id')
            .first()
        )
        return StarlinkClientKitAbonnementSerializer(abonnement, context=self.context).data if abonnement else None
        

class I_historique_consommationSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = historique_consommation
        fields = "__all__"