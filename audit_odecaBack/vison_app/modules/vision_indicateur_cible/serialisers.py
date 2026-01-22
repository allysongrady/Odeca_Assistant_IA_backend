from rest_framework import serializers
from .models import vision_indicateur_cible
from rest_flex_fields import FlexFieldsModelSerializer

from vison_app.modules.vision_objectif_indicateur_effet.serialisers import J_vision_objectif_indicateur_effetSerializers
from vison_app.modules.vision_frequence.serialisers import vision_frequenceSerializers
from vison_app.modules.vision_agence_responsable.serialisers import vision_agence_responsableSerializers

class J_vision_indicateur_cibleSerializers(FlexFieldsModelSerializer):
    id_indicateur_effet = serializers.PrimaryKeyRelatedField(read_only=True)
    code = serializers.CharField(read_only=True)  # Code généré automatiquement
    
    class Meta:
        model=vision_indicateur_cible
        fields="__all__"
        expandable_fields = {
          'id_indicateur_effet': J_vision_objectif_indicateur_effetSerializers,
          'frequence_id': vision_frequenceSerializers,
          'responsable_id': vision_agence_responsableSerializers
          }

class I_vision_indicateur_cibleSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=vision_indicateur_cible
        fields="__all__"