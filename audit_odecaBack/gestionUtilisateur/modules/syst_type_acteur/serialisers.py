from rest_framework import serializers
from .models import syst_type_acteur


class syst_type_acteurSerializers(serializers.ModelSerializer):
    class Meta:
        model=syst_type_acteur
        fields="__all__"
        

      