from ...models import *
from rest_framework import serializers
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from localisation_app.modules.syst_fonction.serialisers import I_SystFonctionSerializer
from gestionUtilisateur.modules.admin_profil_user.serialisers import I_admin_profil_userSerializers
class I_AdminUserSerializer2(FlexFieldsModelSerializer):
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
            'fonction_id': I_SystFonctionSerializer,
        }  
class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token['nom'] = user.nom
        token['prenom'] = user.prenom
        token['log_in'] = user.log_in
        token['telephone'] = user.telephone
        token['code_societe'] = user.code_societe
        token['photo'] = user.photo.url if user.photo else 'N/A'
        token['profil_id'] = getattr(user.profil_id, 'profil_id', 'N/A') if user.profil_id else 'N/A'
        token['fonction_id'] = getattr(user.fonction_id, 'fonction_id', 'N/A') if user.fonction_id else 'N/A'
        token['profil_descr'] = (getattr(user.profil_id, 'profil_descr', 'N/A') if user.profil_id else 'N/A')
        token['fonction_nom'] = (getattr(user.fonction_id, 'description', 'N/A') if user.fonction_id else 'N/A')
 
        return token
