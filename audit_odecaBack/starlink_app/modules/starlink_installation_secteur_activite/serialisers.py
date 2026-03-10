from rest_framework import serializers
from .models import starlink_installation_secteur_activite


class StarlinkInstallationSecteurActiviteSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_installation_secteur_activite
        fields = "__all__"