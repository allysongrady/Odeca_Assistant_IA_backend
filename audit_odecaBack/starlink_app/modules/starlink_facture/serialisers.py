from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import starlink_facture
from ..starlink_client.serialisers import J_StarlinkClientSerializer

from ..starlink_facture_type.serialisers import starlink_facture_typeSerializer
from ..starlink_facture_statut.serialisers import starlink_facture_statutSerializer
from starlink_app.modules.starlink_client_kit_abonnement.serialisers import StarlinkClientKitAbonnementSerializer
from starlink_app.modules.starlink_echeance.serialisers import I_StarlinkEcheanceSerializer

class J_starlink_factureSerializer(FlexFieldsModelSerializer):

    client_id = serializers.PrimaryKeyRelatedField(read_only=True)
    site = serializers.SerializerMethodField()
    type_facture_id = serializers.PrimaryKeyRelatedField(read_only=True)
    statut_id = serializers.PrimaryKeyRelatedField(read_only=True)
    abonnement_id = serializers.PrimaryKeyRelatedField(read_only=True)
    echeance_id = serializers.PrimaryKeyRelatedField(read_only=True)

    def get_site(self, obj):
        return obj.abonnement_id.site if obj.abonnement_id else None


    class Meta:
        model = starlink_facture
        fields = '__all__'
        expandable_fields = {
            'client_id': J_StarlinkClientSerializer,
            'abonnement_id': StarlinkClientKitAbonnementSerializer,
            'statut_id': starlink_facture_statutSerializer,
            'type_facture_id': starlink_facture_typeSerializer,
            'echeance_id': I_StarlinkEcheanceSerializer,
           
        }

class I_starlink_factureSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_facture
        fields = '__all__'
