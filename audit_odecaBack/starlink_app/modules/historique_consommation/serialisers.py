from rest_framework import serializers
from .models import historique_consommation
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from ..starlink_client_kit_abonnement.models import StarlinkClientKitAbonnement
from ..starlink_client_kit_abonnement.serialisers import StarlinkClientKitAbonnementSerializer
from ..starlink_client.serialisers import J_StarlinkClientSerializer

class J_historique_consommationSerializer(FlexFieldsModelSerializer):
    sl = serializers.SerializerMethodField()
 
    class Meta:
        model = historique_consommation
        fields = '__all__'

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
        if not abonnement:
            return None

        data = StarlinkClientKitAbonnementSerializer(
            abonnement,
            context=self.context,
        ).data

        if {'sl.client_id', 'sl.client'} & expands and abonnement.client_id:
            data['client_id'] = J_StarlinkClientSerializer(
                abonnement.client_id,
                context=self.context,
            ).data

        return data
        

class I_historique_consommationSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = historique_consommation
        fields = "__all__"