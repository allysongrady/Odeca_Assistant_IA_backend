from rest_framework import serializers
from .models import starlink_survey_fournisseur_acces_internet

class starlink_survey_fournisseur_acces_internetSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_survey_fournisseur_acces_internet
        fields = '__all__'

class Insertstarlink_survey_fournisseur_acces_internetSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_survey_fournisseur_acces_internet
        fields = "__all__"