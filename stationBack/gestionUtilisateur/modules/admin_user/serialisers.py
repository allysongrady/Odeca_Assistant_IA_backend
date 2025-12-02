from rest_framework import serializers
from ...models import *
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_flex_fields import FlexFieldsModelSerializer
from gestionUtilisateur.modules.admin_profil_user.serialisers import I_admin_profil_userSerializers
from rest_framework.exceptions import AuthenticationFailed
class admin_userSerializers(serializers.ModelSerializer):
    class Meta:
        model=admin_user
        fields="__all__"  
        
class AdminUserSerializer2(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    class Meta:
        model = admin_user
        fields="__all__"
        extra_kwargs = {'admin_id': {'read_only': True}}
class J_AdminUserSerializer2(FlexFieldsModelSerializer):
    password = serializers.CharField(write_only=True)
    profil_id=serializers.PrimaryKeyRelatedField(read_only=True)
    fonction_id=serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model = admin_user_2
        fields="__all__"
        extra_kwargs = {'admin_id': {'read_only': True}}
        expandable_fields = {
            'profil_id': I_admin_profil_userSerializers,
        }  
class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        
        token = super().get_token(user)
        token['nom'] = user.nom
        token['prenom'] = user.prenom
        token['log_in'] = user.log_in
        token['telephone'] = user.telephone
        token['photo'] = user.photo.url if user.photo else 'N/A'
        token['profil_id'] = getattr(user.profil_id, 'profil_id', 'N/A') if user.profil_id else 'N/A'
        # token['direction_id'] = getattr(user.direction_id, 'direction_id', 'N/A') if user.direction_id else 'N/A'
        # token['direction_nom'] = (getattr(user.direction_id, 'direction_nom', 'N/A') if user.direction_id else 'N/A')
        token['profil_descr'] = (getattr(user.profil_id, 'profil_descr', 'N/A') if user.profil_id else 'N/A')
        token['IS_REGION'] = (getattr(user.profil_id, 'IS_REGION', 'N/A') if user.profil_id else 'N/A')
        # token['fonction_id'] = getattr(user.fonction_id, 'id', 'N/A') if user.fonction_id else 'N/A'
        token['fonction_nom'] = (getattr(user.fonction_id, 'description', 'N/A') if user.fonction_id else 'N/A')
 
        return token
    
    def validate(self, attrs):
        is_requerant_input = self.context['request'].data.get("is_requerant", None)
        if is_requerant_input is None:
            raise AuthenticationFailed("Le champ is_requerant est obligatoire.")

        data = super().validate(attrs)

        if int(is_requerant_input) != int(self.user.is_requerant):
            raise AuthenticationFailed("Type d'utilisateur incorrect.")

        if not self.user.is_active:
            raise AuthenticationFailed("Votre compte est désactivé.")

        return data
