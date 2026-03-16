from rest_framework import serializers
from .models import StarlinkAncienClientSpidernetFrauduleux
from gestionUtilisateur.modules.admin_user.models import admin_user_new
from gestionUtilisateur.modules.admin_user.serialisers import I_AdminUserSerializer2


class J_StarlinkAncienClientSpidernetFrauduleuxSerializer(serializers.ModelSerializer):
    user_info = serializers.SerializerMethodField()

    class Meta:
        model = StarlinkAncienClientSpidernetFrauduleux
        fields = '__all__'

    def get_user_info(self, obj):
        if not obj.user_id:
            return None
        try:
            user = admin_user_new.objects.get(admin_id=int(obj.user_id))
            return I_AdminUserSerializer2(user).data
        except (admin_user_new.DoesNotExist, ValueError, TypeError):
            return None


class I_StarlinkAncienClientSpidernetFrauduleuxSerializer(serializers.ModelSerializer):
    class Meta:
        model = StarlinkAncienClientSpidernetFrauduleux
        fields = '__all__'
