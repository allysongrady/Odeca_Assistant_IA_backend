from rest_framework import serializers
from .models import starlink_ticket_categorie

class starlink_ticket_categorieSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_ticket_categorie
        fields = '__all__'

class Insertstarlink_ticket_categorieSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_ticket_categorie
        fields = "__all__"