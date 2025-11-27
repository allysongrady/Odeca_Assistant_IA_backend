from rest_framework import serializers
from .models import SystDirectionService
from localisation_app.modules.syst_direction.serialisers import I_SystDirectionSerializer

class I_SystDirectionService_Serializer(serializers.ModelSerializer):
    class Meta:
        model=SystDirectionService
        fields="__all__"
        
class J_SystDirectionService_Serializer(serializers.ModelSerializer):
    direction_id = I_SystDirectionSerializer()
    class Meta:
        model=SystDirectionService
        fields="__all__"