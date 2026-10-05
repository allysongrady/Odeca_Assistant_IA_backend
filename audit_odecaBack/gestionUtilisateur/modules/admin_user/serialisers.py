# from ...models import *
from rest_framework import serializers
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from localisation_app.modules.syst_fonction.serialisers import I_SystFonctionSerializer
from gestionUtilisateur.modules.admin_profil_user.serialisers import I_admin_profil_userSerializers
from gestionUtilisateur.modules.admin_user.models import admin_user_new
from starlink_app.modules.starlink_client.serialisers import J_StarlinkClientSerializer

class I_AdminUserSerializer2(FlexFieldsModelSerializer):
    password = serializers.CharField(write_only=True)
    class Meta:
        model = admin_user_new
        fields="__all__"
        # extra_kwargs = {'admin_id': {'read_only': True}}
        expandable_fields = {
            'profil_id': I_admin_profil_userSerializers,
            'fonction_id': I_SystFonctionSerializer,
        }

class J_AdminUserSerializer2(FlexFieldsModelSerializer):
    password = serializers.CharField(write_only=True)
    profil_id = I_admin_profil_userSerializers()
    fonction_id = I_SystFonctionSerializer()
    client_id = J_StarlinkClientSerializer()

    class Meta:
        model = admin_user_new
        # model = admin_user
        fields="__all__"
        extra_kwargs = {'admin_id': {'read_only': True}}
        # expandable_fields = {
        #     'profil': I_admin_profil_userSerializers,
        #     'fonction': I_SystFonctionSerializer,
        # }
class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    # Indique à simplejwt que le champ identifiant s'appelle "log_in"
    username_field = 'log_in'

    # Déclarer explicitement le champ log_in (remplace le champ "username" de simplejwt)
    log_in = serializers.CharField()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Supprimer le champ "username" si simplejwt l'a quand même créé
        self.fields.pop('username', None)

    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token['nom'] = user.nom
        token['color'] = user.color
        token['prenom'] = user.prenom
        token['log_in'] = user.log_in
        token['telephone'] = user.telephone
        token['code_societe'] = user.code_societe
        token['photo'] = user.photo.url if user.photo else 'N/A'
        # token['color'] = user.color if user.color else 'N/A'
        token['profil_id'] = getattr(user.profil_id, 'profil_id', 'N/A') if user.profil_id else 'N/A'
        token['fonction_id'] = getattr(user.fonction_id, 'id', 'N/A') if user.fonction_id else 'N/A'
        token['profil_descr'] = (getattr(user.profil_id, 'profil_descr', 'N/A') if user.profil_id else 'N/A')
        token['fonction_nom'] = (getattr(user.fonction_id, 'description', 'N/A') if user.fonction_id else 'N/A')
        # token['client_id'] = user.client_id if user.client_id else 'N/A'
        token['client_id'] = getattr(user.client_id, 'id', None)

        return token

# from django.apps import apps
# from rest_framework import serializers
# from rest_flex_fields.serializers import FlexFieldsModelSerializer
# from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
# from localisation_app.modules.syst_fonction.serialisers import I_SystFonctionSerializer
# from gestionUtilisateur.modules.admin_profil_user.serialisers import I_admin_profil_userSerializers
# from .models import admin_user_new

# # NE PAS IMPORTER J_StarlinkClientSerializer ici pour éviter la circularité
# # from starlink_app.modules.starlink_client.serialisers import J_StarlinkClientSerializer

# class I_AdminUserSerializer2(FlexFieldsModelSerializer):
#     password = serializers.CharField(write_only=True)
    
#     class Meta:
#         model = admin_user_new
#         fields = "__all__"
#         expandable_fields = {
#             'profil_id': I_admin_profil_userSerializers,
#             'fonction_id': I_SystFonctionSerializer,
#         }

# class J_AdminUserSerializer2(FlexFieldsModelSerializer):
#     password = serializers.CharField(write_only=True)
#     profil_id = I_admin_profil_userSerializers()
#     fonction_id = I_SystFonctionSerializer()
#     client_id = serializers.SerializerMethodField()  # Utiliser SerializerMethodField

#     class Meta:
#         model = admin_user_new
#         fields = "__all__"
#         extra_kwargs = {'admin_id': {'read_only': True}}

#     def get_client_id(self, obj):
#         """Récupère le client avec importation tardive pour éviter la circularité"""
#         if obj.client_id:
#             # Import à l'intérieur de la méthode pour éviter l'import circulaire
#             from starlink_app.modules.starlink_client.serialisers import J_StarlinkClientSerializer
#             return J_StarlinkClientSerializer(obj.client_id).data
#         return None

# class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
#     @classmethod
#     def get_token(cls, user):
#         token = super().get_token(user)
#         token['nom'] = user.nom
#         token['color'] = user.color
#         token['prenom'] = user.prenom
#         token['log_in'] = user.log_in
#         token['telephone'] = user.telephone
#         token['code_societe'] = user.code_societe
#         token['photo'] = user.photo.url if user.photo else 'N/A'
#         token['profil_id'] = getattr(user.profil_id, 'profil_id', 'N/A') if user.profil_id else 'N/A'
#         token['fonction_id'] = getattr(user.fonction_id, 'id', 'N/A') if user.fonction_id else 'N/A'
#         token['profil_descr'] = (getattr(user.profil_id, 'profil_descr', 'N/A') if user.profil_id else 'N/A')
#         token['fonction_nom'] = (getattr(user.fonction_id, 'description', 'N/A') if user.fonction_id else 'N/A')
        
#         # Récupération du client avec importation tardive
#         if user.client_id:
#             from starlink_app.modules.starlink_client.serialisers import J_StarlinkClientSerializer
#             token['client_id'] = J_StarlinkClientSerializer(user.client_id).data
#         else:
#             token['client_id'] = None

#         return token