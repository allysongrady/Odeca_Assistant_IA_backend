from rest_framework import serializers
from .models import *
from localisation_app.modules.provinces.serialisers import provincesSerializers
from localisation_app.modules.communes.serialisers import communesSerializers
from localisation_app.modules.zones.serialisers import zonesSerializers
from localisation_app.modules.collines.serialisers import collinesSerializers
from localisation_app.modules.collines.models import syst_collines
from cafe_app.modules.cafe_site.serialisers import jointurecafe_siteSerializers
from cafe_app.modules.cafe_cafeiculteur.serialisers import jointurecafe_cafeiculteurSerializers
from cafe_app.modules.cafe_site_proprio.serialisers import cafe_site_proprioSerializers
from cafe_app.modules.cafe_site_type.serialisers import cafe_site_typeSerializers
from cafe_app.modules.cafe_site.models import cafe_site
from cafe_app.modules.cafe_region.models import cafe_region
from cafe_app.modules.cafe_region.serialisers import I_cafe_regionSerializers 


class jointurecafe_site_achatSerializers(serializers.ModelSerializer):
    # CODE_CAFEICULTEUR=jointurecafe_cafeiculteurSerializers()
    PROVINCE_ID=provincesSerializers()
    COMMUNE_ID=communesSerializers()
    ZONE_ID=zonesSerializers()
    SITE_ID=jointurecafe_siteSerializers()
    PROPRIETAIRE_SITE_ID=cafe_site_proprioSerializers()
    TYPE_SITE_ID=cafe_site_typeSerializers()
    REGION = serializers.SerializerMethodField()
    COLLINE=serializers.SerializerMethodField()
    class Meta:
        model=cafe_site_achat
        fields="__all__"
        extra_fields = ['REGION','COLLINE']
        
    def get_REGION(self, obj):
        try:
            region = cafe_region.objects.get(REGION_ID=obj.RT)
            return I_cafe_regionSerializers(region).data
        except cafe_region.DoesNotExist:
            return None   
         
    def get_COLLINE(self, obj):
        try:
            colline = syst_collines.objects.get(COLLINE_ID=obj.COLLINE_ID)
            return collinesSerializers(colline).data
        except syst_collines.DoesNotExist:
            return None    
        
           
class insertcafe_site_achatSerializers(serializers.ModelSerializer):
    SITE_ID = jointurecafe_siteSerializers()

    class Meta:
        model=cafe_site_achat
        fields="__all__"
class insertcafe_site_achatSerializers2(serializers.ModelSerializer):
    class Meta:
        model=cafe_site_achat
        fields="__all__"
 
       