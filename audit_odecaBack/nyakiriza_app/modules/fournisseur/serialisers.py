from rest_framework import serializers

from .models import fournisseur


class J_fournisseurSerializer(serializers.ModelSerializer):
    class Meta:
        model = fournisseur
        fields = "__all__"


class I_fournisseurSerializer(serializers.ModelSerializer):
    class Meta:
        model = fournisseur
        fields = "__all__"