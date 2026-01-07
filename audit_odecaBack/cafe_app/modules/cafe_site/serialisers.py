from rest_framework import serializers
from .models import *
from localisation_app.modules.provinces.serialisers import provincesSerializers
from localisation_app.modules.communes.serialisers import exclure_communesSerializers
from localisation_app.modules.zones.serialisers import zonesSerializers
from localisation_app.modules.collines.serialisers import collinesSerializers
from cafe_app.modules.cafe_site_proprio.serialisers import *
from cafe_app.modules.cafe_site_type.serialisers import cafe_site_typeSerializers
from localisation_app.modules.syst_sous_colline.serialisers import syst_sous_collineSerializers

from cafe_app.modules.cafe_region.models import cafe_region
from cafe_app.modules.cafe_region.serialisers import I_cafe_regionSerializers

from localisation_app.modules.collines.serialisers import collinesSerializers
from localisation_app.modules.collines.models import syst_collines
from localisation_app.modules.syst_sous_colline.models import syst_sous_colline
from localisation_app.modules.syst_sous_colline.serialisers import syst_sous_collineSerializers
# =======================================
# LES SERIALIZERS
# =======================================
class jointurecafe_siteSerializers(serializers.ModelSerializer):
    TYPE_SITE_ID=cafe_site_typeSerializers()
    PROPRIETAIRE_SITE_ID=cafe_site_proprioSerializers()
    PROVINCE_ID=provincesSerializers()
    COMMUNE_ID=exclure_communesSerializers()
    ZONE_ID=zonesSerializers()
    REGION = serializers.SerializerMethodField()
    COLLINE=serializers.SerializerMethodField()
    # SOUS_COLLINE=serializers.SerializerMethodField()
    class Meta:
        model=cafe_site
        fields="__all__"
        extra_fields = ['REGION','COLLINE','SOUS_COLLINE']

   
    def get_REGION(self, obj):
        try:
            region = cafe_region.objects.get(REGION_ID=obj.RT)
            return I_cafe_regionSerializers(region).data
        except cafe_region.DoesNotExist:
            return None
        
    def get_COLLINE(self, obj):
        try:
            colline = syst_collines.objects.get(COLLINE_ID=obj.COLINNE_ID)
            return collinesSerializers(colline).data
        except syst_collines.DoesNotExist:
            return None 
        
class insertcafe_siteSerializers(serializers.ModelSerializer):
    class Meta:
        model = cafe_site
        fields = '__all__'

