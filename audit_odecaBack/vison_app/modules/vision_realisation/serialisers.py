from rest_framework import serializers
from .models import vision_realisation
from rest_flex_fields import FlexFieldsModelSerializer
from vison_app.modules.vision_valuer_cible.serialisers import J_vision_valuer_cibleSerializers
from vison_app.modules.vision_realisation_statut.serialisers import vision_realisation_statutSerializer
from gestionUtilisateur.modules.admin_user.serialisers import J_AdminUserSerializer2

class J_vision_realisationSerializers(FlexFieldsModelSerializer):
    valeur_cible_id = serializers.PrimaryKeyRelatedField(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(read_only=True)
    statut_id = serializers.PrimaryKeyRelatedField(read_only=True)
    
    class Meta:
        model = vision_realisation
        fields = "__all__"
        expandable_fields = {
            'valeur_cible_id': J_vision_valuer_cibleSerializers,
            'user_id': J_AdminUserSerializer2,
            'statut_id': vision_realisation_statutSerializer,
        }

class I_vision_realisationSerializers(FlexFieldsModelSerializer):
    class Meta:
        model = vision_realisation
        fields = "__all__"