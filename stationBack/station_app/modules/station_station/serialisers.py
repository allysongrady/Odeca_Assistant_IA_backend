from stationBack.station_app.modules.station_affectation import serializers
from .models import station_station
from rest_flex_fields import FlexFieldsModelSerializer
from societe_app.modules.societe_societe.models import societe_societe
class I_station_stationSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=station_station
        fields="__all__"
        
class Station_societeSerializer(serializers.ModelSerializer):
    societe = serializers.SerializerMethodField()

    class Meta:
        model = station_station
        fields = "__all__"

    def get_societe(self, obj):
        soc = societe_societe.objects.filter(code_societe=obj.code_societe).first()
        if soc:
            return I_station_stationSerializers(soc).data
        return None