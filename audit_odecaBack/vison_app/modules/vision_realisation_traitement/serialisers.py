from rest_framework import serializers
from .models import vision_realisation_traitement
from rest_flex_fields import FlexFieldsModelSerializer
from vison_app.modules.vision_realisation.serialisers import J_vision_realisationSerializers
from vison_app.modules.vision_realisation_statut.serialisers import vision_realisation_statutSerializer
from gestionUtilisateur.modules.admin_user.serialisers import I_AdminUserSerializer2

class J_vision_realisation_traitementSerializers(FlexFieldsModelSerializer):
    realisation_id = serializers.PrimaryKeyRelatedField(read_only=True)
    statut_id = serializers.PrimaryKeyRelatedField(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model=vision_realisation_traitement
        fields="__all__"
        expandable_fields = {
          'realisation_id': J_vision_realisationSerializers,
          'statut_id': vision_realisation_statutSerializer,
          'user_id': I_AdminUserSerializer2,
          }

class I_vision_realisation_traitementSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=vision_realisation_traitement
        fields="__all__"