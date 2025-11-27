from rest_framework import serializers
from .models import syst_sous_colline
from localisation_app.modules.collines.serialisers import collinesSerializers

class syst_sous_collineSerializers(serializers.ModelSerializer):
    COLLINE_ID=collinesSerializers()
    class Meta:
        model=syst_sous_colline
        fields="__all__"
class insertsyst_sous_collineSerializers(serializers.ModelSerializer):
    class Meta:
        model=syst_sous_colline
        fields="__all__"
        
    
 
       