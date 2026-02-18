
from rest_framework import serializers
from .models import MeteoActeurCategorie

class MeteoActeurCategorieSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoActeurCategorie
        fields = "__all__"


class InsertMeteoActeurCategorieSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoActeurCategorie
        fields = "__all__"
        read_only_fields = ["id", "created_at"]

