from rest_framework import serializers
from .models import StarlinkTypeRecouvrement


class StarlinkTypeRecouvrementSerializer(serializers.ModelSerializer):
    class Meta:
        model = StarlinkTypeRecouvrement
        fields = '__all__'
