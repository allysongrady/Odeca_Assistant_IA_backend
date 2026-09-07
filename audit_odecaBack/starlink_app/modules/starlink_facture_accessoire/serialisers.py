from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import starlink_facture_accessoire


class I_starlink_facture_accessoireSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_facture_accessoire
        fields = '__all__'


class J_starlink_facture_accessoireSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = starlink_facture_accessoire
        fields = ['id_facture_accessoire', 'facture_id', 'accessoire_id', 'quantite', 'date_insertion']
        expandable_fields = {}
