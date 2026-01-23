from rest_framework import serializers
from .models import vision_indicateur_cible
from rest_flex_fields import FlexFieldsModelSerializer

from vison_app.modules.vision_objectif_indicateur_effet.serialisers import J_vision_objectif_indicateur_effetSerializers
from vison_app.modules.vision_frequence.serialisers import vision_frequenceSerializers
from vison_app.modules.vision_agence_responsable.serialisers import vision_agence_responsableSerializers
from vison_app.modules.vision_glob_indicateur_cible.serialisers import J_vision_glob_indicateur_cibleSerializers

class J_vision_indicateur_cibleSerializers(FlexFieldsModelSerializer):
    id_indicateur_effet = serializers.PrimaryKeyRelatedField(read_only=True)
    code = serializers.CharField(read_only=True)  # Code généré automatiquement
    
    class Meta:
        model=vision_indicateur_cible
        fields="__all__"
        expandable_fields = {
          'id_indicateur_effet': J_vision_objectif_indicateur_effetSerializers,
          'frequence_id': vision_frequenceSerializers,
          'responsable_id': vision_agence_responsableSerializers,
          'id_indicateur_cible': J_vision_glob_indicateur_cibleSerializers,
          'id_variable_cible': J_vision_variable_cibleSerializers,
          'id_objectif': J_vision_objectifSerializers,
          }

class I_vision_indicateur_cibleSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=vision_indicateur_cible
        fields="__all__"
