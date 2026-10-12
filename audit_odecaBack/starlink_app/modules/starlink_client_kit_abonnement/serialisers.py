from rest_framework import serializers
from starlink_app.modules.starlink_gestionnaires.serialisers import J_StarlinkGestionnairesSerializer
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from .models import StarlinkClientKitAbonnement
from ..starlink_type_kit.serialisers import StarlinkTypeKitSerializer
from ..starlink_type_abonnement.serialisers import StarlinkTypeAbonnementSerializer
from ..starlink_client.serialisers import J_StarlinkClientSerializer


class StatutAbonnementField(serializers.Field):
    STATUS_LABELS = {
        'prepaye': 1,
        'prépayé': 1,
        'paye_en_avance': 1,
        'sponsor': 2,
    }
    DISPLAY_LABELS = {1: 'prepaye', 2: 'sponsor'}

    def to_internal_value(self, data):
        if isinstance(data, str):
            normalized = data.strip().lower()
            if normalized in self.STATUS_LABELS:
                return self.STATUS_LABELS[normalized]
            data = normalized

        try:
            status_value = int(data)
        except (TypeError, ValueError):
            raise serializers.ValidationError(
                'Valeurs acceptées: prepaye (1), sponsor (2), 1 ou 2.'
            )

        if status_value not in (1, 2):
            raise serializers.ValidationError(
                'Le statut doit être prepaye (1) ou sponsor (2).'
            )
        return status_value

    def to_representation(self, value):
        return self.DISPLAY_LABELS.get(value, value)


class StarlinkClientKitAbonnementSerializer(FlexFieldsModelSerializer):
    statut_abonnement = StatutAbonnementField(read_only=True)

    
    class Meta:
        model = StarlinkClientKitAbonnement
        fields = '__all__'
        expandable_fields = {
            'type_kit': StarlinkTypeKitSerializer,
            'type_abonnement': StarlinkTypeAbonnementSerializer,
            'client_id': J_StarlinkClientSerializer,
            'gestionnaire_id': J_StarlinkGestionnairesSerializer,
        }

class InsertStarlinkClientKitAbonnementSerializer(serializers.ModelSerializer):
    statut_abonnement = StatutAbonnementField(required=False)
    statut = serializers.IntegerField(required=False)
    periode = serializers.DateField(required=False, allow_null=True)
    
    class Meta:
        model = StarlinkClientKitAbonnement
        fields = [
            'code_client', 'service_line', 'site', 'type_kit', 'type_abonnement',
            'client_id', 'gestionnaire_id', 'kit_number', 'device_id',
            'statut', 'statut_abonnement', 'periode',
        ]