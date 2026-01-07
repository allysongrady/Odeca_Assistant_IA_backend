from rest_framework import serializers
from .models import *
# from localisation_app.modules.provinces.serialisers import provincesSerializers
# from localisation_app.modules.communes.serialisers import exclure_communesSerializers
# from localisation_app.modules.zones.serialisers import zonesSerializers
from cafe_app.modules.cafe_site.serialisers import jointurecafe_siteSerializers
from cafe_app.modules.cafe_site.serialisers import jointurecafe_siteSerializers
from cafe_app.modules.cafe_site.models import cafe_site
# from cafe_app.modules.cafe_region.models import cafe_region
# from cafe_app.modules.cafe_region.serialisers import I_cafe_regionSerializers
# from localisation_app.modules.collines.serialisers import collinesSerializers
# from localisation_app.modules.collines.models import syst_collines

class jointurecafe_cafeiculteurSerializers(serializers.ModelSerializer):
    REFERENCE_ID=serializers.SerializerMethodField()
    # PROVINCE_ID=provincesSerializers()
    # COMMUNE_ID=exclure_communesSerializers()
    # ZONE_ID=zonesSerializers()
    REGION = serializers.SerializerMethodField()
    COLLINE=serializers.SerializerMethodField()
   
    class Meta:
        model = cafe_cafeiculteur
        fields = "__all__"
        extra_fields = ['REGION','COLLINE','SOUS_COLLINE']

    # def get_REGION(self, obj):
    #     try:
    #         region = cafe_region.objects.get(REGION_ID=obj.RT)
    #         return I_cafe_regionSerializers(region).data
    #     except cafe_region.DoesNotExist:
    #         return None

    # def get_COLLINE(self, obj):
    #     try:
    #         colline = syst_collines.objects.get(COLLINE_ID=obj.COLLINE_ID)
    #         return collinesSerializers(colline).data
    #     except syst_collines.DoesNotExist:
    #         return None 
        

    def get_REFERENCE_ID(self, obj):
        try:
            site = cafe_site.objects.get(SITE_ID=obj.REFERENCE_ID)
            return jointurecafe_siteSerializers(site).data
        except cafe_site.DoesNotExist:
            return None 

class insertcafe_cafeiculteurSerializers(serializers.ModelSerializer):
    class Meta:
        model=cafe_cafeiculteur
        fields="__all__"
