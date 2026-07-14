from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import starlink_contrat
from ..starlink_type_kit.serialisers import StarlinkTypeKitSerializer
from ..starlink_type_abonnement.serialisers import StarlinkTypeAbonnementSerializer
from ..starlink_client.serialisers import J_StarlinkClientSerializer
from gestionUtilisateur.modules.admin_user.serialisers import I_AdminUserSerializer2

class J_starlink_contratSerializer(FlexFieldsModelSerializer):
    type_kit_id = serializers.PrimaryKeyRelatedField(read_only=True)
    type_abonnement_id = serializers.PrimaryKeyRelatedField(read_only=True)
    client_id = serializers.PrimaryKeyRelatedField(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = starlink_contrat
        fields = '__all__'
        expandable_fields = {
            'type_kit_id': StarlinkTypeKitSerializer,
            'type_abonnement_id': StarlinkTypeAbonnementSerializer,
            'client_id': J_StarlinkClientSerializer,
            'user_id': I_AdminUserSerializer2
        }


from django.db import transaction
from ..starlink_contrat_kits.models import starlink_contrat_kits

class I_starlink_contratSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_contrat
        fields = '__all__'

    @transaction.atomic
    def create(self, validated_data):

        kits = validated_data.pop("kits", [])

        contrat = starlink_contrat.objects.create(**validated_data)

        for item in kits:

            starlink_contrat_kits.objects.create(
                contrat_id=contrat,
                kit_id=int(item.get("kit_id")),
                abonnement_id=int(item.get("abonnement_id")),
                nbre=int(item.get("nbre"))
            )

        return contrat