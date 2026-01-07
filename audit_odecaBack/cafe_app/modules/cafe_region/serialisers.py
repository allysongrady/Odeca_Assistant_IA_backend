from rest_framework import serializers
from .models import cafe_region
from localisation_app.modules.provinces.models import syst_provinces
from localisation_app.modules.provinces.serialisers import provincesSerializers

class cafe_regionSerializers(serializers.ModelSerializer):
    region_commune = serializers.StringRelatedField(many=True)
    province = serializers.SerializerMethodField()
    class Meta:
        model=cafe_region
        fields = ["REGION_ID","REGION_DESCR","LATITUDE","COULEUR","LONGITUDE","region_commune","province"]
    def get_province(self, obj):
        related_provinces_ids = syst_provinces.objects.filter(
            provinces__REGION_ID=obj
        ).values_list('PROVINCE_ID', flat=True).distinct()
        return list(related_provinces_ids)

class I_cafe_regionSerializers(serializers.ModelSerializer):
    class Meta:
        model=cafe_region
        fields="__all__"