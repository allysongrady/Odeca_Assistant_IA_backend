# from rest_framework import serializers
# from rest_flex_fields import FlexFieldsModelSerializer

# from localisation_app.modules.collines.serialisers import collinesSerializers
# from localisation_app.modules.communes.serialisers import communesSerializers
# from localisation_app.modules.zones.serialisers import zonesSerializers
# from starlink_app.modules.starlink_canaux.serialisers import I_StarlinkCanauxSerializer
# from starlink_app.modules.starlink_contact_sens.serialisers import J_StarlinkContactSensSerializer
# from localisation_app.modules.provinces.serialisers import provincesSerializers
# from .models import StarlinkClient
# from ..starlink_type_client.serialisers import J_StarlinkTypeClientSerializer
# from ..starlink_client_nature.serialisers import StarlinkClientNatureSerializer
# from ..starlink_client_kit_abonnement.models import StarlinkClientKitAbonnement
# from ..starlink_type_kit.serialisers import StarlinkTypeKitSerializer
# from ..starlink_type_abonnement.serialisers import StarlinkTypeAbonnementSerializer
# # from gestionUtilisateur.modules.admin_user.serialisers import J_AdminUserSerializer2

# from ..starlink_canaux.serialisers import I_StarlinkCanauxSerializer


# class J_StarlinkClientSerializer(FlexFieldsModelSerializer):
#     """
#     Serializer pour la lecture des clients Starlink (avec relations)
#     """
    
#     type_client = J_StarlinkTypeClientSerializer(read_only=True)
#     nature_client_id = StarlinkClientNatureSerializer(read_only=True)
#     # creer_par = J_AdminUserSerializer2(read_only=True)

#     # --- nouveaux champs géographiques ---
#     province_id = provincesSerializers(read_only=True)
#     commune_id = communesSerializers(read_only=True)
#     zone_id = zonesSerializers(read_only=True)
#     colline_id = collinesSerializers(read_only=True)
#     sens_id = J_StarlinkContactSensSerializer(read_only=True)
#     canal_id = I_StarlinkCanauxSerializer(read_only=True)
#     referral_source_id = I_StarlinkCanauxSerializer(read_only=True)
    
#     class Meta:
#         model = StarlinkClient
#         fields = '__all__'
#         expandable_fields = {
#             # 'creer_par': J_AdminUserSerializer2,
#             'type_client': J_StarlinkTypeClientSerializer,
#             'nature_client_id': StarlinkClientNatureSerializer,
#             'province_id': provincesSerializers,
#             'commune_id': communesSerializers,
#             'zone_id': zonesSerializers,
#             'colline_id': collinesSerializers,
#             'sens_id': J_StarlinkContactSensSerializer,
#             'canal_id': I_StarlinkCanauxSerializer,
#             'referral_source_id': I_StarlinkCanauxSerializer,
#         }
        

# from django.db import IntegrityError
# import uuid

# def _generate_unique_nif():
#     """Génère un NIF unique garanti (15 chiffres, format 000000000000001)"""
#     import random
    
#     # Récupérer l'ID client maximum
#     max_client_id = StarlinkClient.objects.count()
#     new_num = max_client_id + 1
    
#     # Formater avec 15 chiffres
#     new_nif = str(new_num).zfill(15)
    
#     # Vérification de sécurité
#     while StarlinkClient.objects.filter(nif=new_nif).exists():
#         new_num += 1
#         new_nif = str(new_num).zfill(15)
    
#     return new_nif


# import random

# def _generate_unique_telephone():
#     """
#     Génère un numéro de téléphone unique avec le code +257 suivi de 8 chiffres
#     Les numéros burundais commencent généralement par 6, 7, 8 ou 9
#     """
#     while True:
#         # Premier chiffre doit être 6, 7, 8 ou 9 (valide au Burundi)
#         first_digit = random.choice(['6', '7', '8', '9'])
#         # Les 7 chiffres suivants sont aléatoires
#         remaining_digits = ''.join(random.choices('0123456789', k=7))
#         digits = first_digit + remaining_digits
        
#         value = f"+257{digits}"
        
#         # Vérifie si le numéro existe déjà
#         if not StarlinkClient.objects.filter(telephone=value).exists():
#             return value

# def _generate_unique_email():
#     """Génère un email unique garanti"""
#     while True:
#         value = f"nc-{uuid.uuid4().hex[:10]}@non-communique.local"
#         if not StarlinkClient.objects.filter(email=value).exists():
#             return value


# class I_StarlinkClientSerializer(serializers.ModelSerializer):
#     """
#     Serializer pour la création/modification des clients Starlink
#     """
    
#     class Meta:
#         model = StarlinkClient
#         fields = [
#             'id', 'nom', 'type_client', 'telephone', 'email', 
#             'personne_contact', 'nature_client_id', 'nif', 'adresse',
#             # --- nouveaux champs ---
#             'province_id', 'commune_id', 'zone_id', 'colline_id',
#             'sens_id', 'canal_id',
#             'telephone_non_communique', 'email_non_communique', 'nif_non_communique',
#             'reference_nom', 'reference_email', 'reference_telephone','is_active','creer_par','referral_source_id'
#         ]
#         extra_kwargs = {
#             'id': {'read_only': True},
#             'nif': {'required': False, 'allow_null': True, 'allow_blank': True},
#             'telephone': {'required': False, 'allow_null': True, 'allow_blank': True},
#             'email': {'required': False, 'allow_null': True, 'allow_blank': True},
#         }
    
#     def validate_email(self, value):
#         if value and not value.strip():
#             return None
#         return value.strip() if value else value
    
#     def validate_telephone(self, value):
#         if value and not value.strip():
#             return None
#         return value.strip() if value else value
    
#     def validate_nom(self, value):
#         if value and not value.strip():
#             raise serializers.ValidationError("Le nom ne peut pas être vide")
#         return value.strip() if value else value
    
#     def validate_nif(self, value):
#         """Nettoyer le NIF et vérifier l'unicité (validation côté Django)"""
#         if not value or not value.strip():
#             return None
        
#         value = value.strip()

#         # Vérifier que le NIF est composé uniquement de chiffres
#         if not value.isdigit():
#             raise serializers.ValidationError("Le NIF doit contenir uniquement des chiffres.")

#         # Vérifier la longueur maximale
#         if len(value) > 15:
#             raise serializers.ValidationError("Le NIF ne doit pas dépasser 15 chiffres.")

#         instance = self.instance
#         if instance:
#             exists = StarlinkClient.objects.filter(nif=value).exclude(pk=instance.pk).exists()
#         else:
#             exists = StarlinkClient.objects.filter(nif=value).exists()
        
#         if exists:
#             raise serializers.ValidationError("Ce NIF existe déjà.")
        
#         return value

#     def validate(self, attrs):
#         """
#         Si un flag 'non communiqué' est à 1, générer automatiquement
#         une valeur unique pour le champ correspondant.
#         """
#         # telephone_non_communique = 1 → générer un téléphone unique
#         if attrs.get('telephone_non_communique') == 1:
#             attrs['telephone'] = _generate_unique_telephone()

#         # email_non_communique = 1 → générer un email unique
#         if attrs.get('email_non_communique') == 1:
#             attrs['email'] = _generate_unique_email()

#         # nif_non_communique = 1 → générer un NIF unique
#         if attrs.get('nif_non_communique') == 1:
#             attrs['nif'] = _generate_unique_nif()

#         return attrs
    
#     def create(self, validated_data):
#         """Création avec gestion de l'unicité (validation côté base de données)"""
#         try:
#             return super().create(validated_data)
#         except IntegrityError as e:
#             if 'nif' in str(e).lower() or 'duplicate key' in str(e).lower():
#                 raise serializers.ValidationError({
#                     'nif': 'Ce NIF existe déjà.'
#                 })
#             raise serializers.ValidationError({
#                 'non_field_errors': [f"Erreur de base de données: {str(e)}"]
#             })
    
#     def update(self, instance, validated_data):
#         """Mise à jour avec gestion de l'unicité (validation côté base de données)"""
#         try:
#             return super().update(instance, validated_data)
#         except IntegrityError as e:
#             if 'nif' in str(e).lower() or 'duplicate key' in str(e).lower():
#                 raise serializers.ValidationError({
#                     'nif': 'Ce NIF est déjà utilisé par un autre client.'
#                 })
#             raise serializers.ValidationError({
#                 'non_field_errors': [f"Erreur de base de données: {str(e)}"]
#             })

# from gestionUtilisateur.modules.admin_user.models import admin_user_new
# from localisation_app.modules.provinces.models import syst_provinces
# from localisation_app.modules.communes.models import syst_communes
# from localisation_app.modules.zones.models import syst_zones

# class StarlinkClientReadSerializer(FlexFieldsModelSerializer):
#     """
#     Serializer optimisé pour la lecture seule (code contient la valeur de code_new)
#     Inclut les kits, abonnements et service lines associés
#     """
#     utilisateur = serializers.SerializerMethodField()
#     nombre_abo = serializers.IntegerField(read_only=True)
#     type_client = J_StarlinkTypeClientSerializer(read_only=True)
#     nature_client_id = StarlinkClientNatureSerializer(read_only=True)
#     code = serializers.SerializerMethodField()
#     kits_abonnements = serializers.SerializerMethodField()

#     # --- champs géographiques (IntegerField → SerializerMethodField) ---
#     province_id = serializers.SerializerMethodField()
#     commune_id = serializers.SerializerMethodField()
#     zone_id = serializers.SerializerMethodField()
#     colline_id = serializers.SerializerMethodField()
#     sens_id = serializers.SerializerMethodField()
#     canal_id = serializers.SerializerMethodField()

#     class Meta:
#         model = StarlinkClient
#         fields = [
#             'id', 'nom', 'type_client', 'telephone', 'email',
#             'code', 'personne_contact', 'nature_client_id',
#             'nif', 'adresse', 'kits_abonnements', 'nombre_abo', 'utilisateur',
#             'province_id', 'commune_id', 'zone_id', 'colline_id',
#             'sens_id', 'canal_id',
#             'telephone_non_communique', 'email_non_communique', 'nif_non_communique',
#             'reference_nom', 'reference_email', 'reference_telephone',
#             'creer_par','referral_source_id'
#         ]
#         read_only_fields = ['id', 'code', 'kits_abonnements', 'nombre_abo']

#     def get_province_id(self, obj):
#         if not obj.province_id:
#             return None
#         try:
#             instance = syst_provinces.objects.get(pk=obj.province_id)
#             return provincesSerializers(instance).data
#         except syst_provinces.DoesNotExist:
#             return None

#     def get_commune_id(self, obj):
#         if not obj.commune_id:
#             return None
#         try:
#             instance = syst_communes.objects.get(pk=obj.commune_id)
#             return communesSerializers(instance).data
#         except syst_communes.DoesNotExist:
#             return None

#     def get_zone_id(self, obj):
#         if not obj.zone_id:
#             return None
#         try:
#             instance = syst_zones.objects.get(pk=obj.zone_id)
#             return zonesSerializers(instance).data
#         except syst_zones.DoesNotExist:
#             return None

#     def get_colline_id(self, obj):
#         if not obj.colline_id:
#             return None
#         try:
#             from localisation_app.modules.collines.models import syst_collines
#             instance = syst_collines.objects.get(pk=obj.colline_id)
#             return collinesSerializers(instance).data
#         except Exception:
#             return None

#     def get_sens_id(self, obj):
#         if not obj.sens_id:
#             return None
#         try:
#             from starlink_app.modules.starlink_contact_sens.models import starlink_contact_sens
#             instance = starlink_contact_sens.objects.get(pk=obj.sens_id)
#             return J_StarlinkContactSensSerializer(instance).data
#         except Exception:
#             return None

#     def get_canal_id(self, obj):
#         if not obj.canal_id:
#             return None
#         try:
#             from starlink_app.modules.starlink_canaux.models import StarlinkCanaux
#             instance = StarlinkCanaux.objects.get(pk=obj.canal_id)
#             return I_StarlinkCanauxSerializer(instance).data
#         except Exception:
#             return None
    
#     def get_utilisateur(self, obj):
#         user = admin_user_new.objects.filter(client_id__id=int(obj.id)).first()

#         if not user:
#             return None

#         return {
#             'id': user.admin_id,
#             'nom': user.nom,
#             'prenom': user.prenom,
#             'log_in': user.log_in,
#             'email_pro': user.email_pro,
#             'telephone': user.telephone,
#             'photo': user.photo.url if user.photo else None,
#             'date_create': user.date_create,
#         }
    
#     def get_code(self, obj):
#         """
#         Retourne la valeur de code_new dans le champ code
#         """
#         return obj.code_new if obj.code_new else obj.code
    
#     def get_kits_abonnements(self, obj):
#         """
#         Retourne tous les kits, abonnements et service lines associés au client
#         """
#         kits_abonnements = StarlinkClientKitAbonnement.objects.filter(
#             client_id=obj.id
#         ).select_related('type_kit', 'type_abonnement', 'gestionnaire_id', 'gestionnaire_id__user_id')
        
#         result = []
#         for ka in kits_abonnements:
#             gestionnaire_data = None
#             if ka.gestionnaire_id:
#                 gestionnaire_data = {
#                     'id': ka.gestionnaire_id.id,
#                     'description': ka.gestionnaire_id.description,
#                 }
#                 if ka.gestionnaire_id.user_id:
#                     gestionnaire_data['user'] = {
#                         'id': ka.gestionnaire_id.user_id.admin_id,
#                         'nom': ka.gestionnaire_id.user_id.nom,
#                         'prenom': ka.gestionnaire_id.user_id.prenom,
#                         'email': ka.gestionnaire_id.user_id.email_pro,
#                     }
            
#             result.append({
#                 'id': ka.id,
#                 'code_client': ka.code_client,
#                 'service_line': ka.service_line,
#                 'site': ka.site,
#                 'statut': ka.statut,
#                 'date_insertion': ka.date_insertion,
#                 'type_kit': StarlinkTypeKitSerializer(ka.type_kit).data if ka.type_kit else None,
#                 'type_abonnement': StarlinkTypeAbonnementSerializer(ka.type_abonnement).data if ka.type_abonnement else None,
#                 'gestionnaire': gestionnaire_data
#             })
        
#         return result

#=======================================================

from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer

from localisation_app.modules.collines.serialisers import collinesSerializers
from localisation_app.modules.communes.serialisers import communesSerializers
from localisation_app.modules.zones.serialisers import zonesSerializers
from starlink_app.modules.starlink_canaux.serialisers import I_StarlinkCanauxSerializer
from starlink_app.modules.starlink_contact_sens.serialisers import J_StarlinkContactSensSerializer
from localisation_app.modules.provinces.serialisers import provincesSerializers
from .models import StarlinkClient
from ..starlink_type_client.serialisers import J_StarlinkTypeClientSerializer
from ..starlink_client_nature.serialisers import StarlinkClientNatureSerializer
from ..starlink_client_kit_abonnement.models import StarlinkClientKitAbonnement
from ..starlink_type_kit.serialisers import StarlinkTypeKitSerializer
from ..starlink_type_abonnement.serialisers import StarlinkTypeAbonnementSerializer
# from gestionUtilisateur.modules.admin_user.serialisers import J_AdminUserSerializer2

from ..starlink_canaux.serialisers import I_StarlinkCanauxSerializer

from django.db import IntegrityError
import uuid
import random


class J_StarlinkClientSerializer(FlexFieldsModelSerializer):
    """
    Serializer pour la lecture des clients Starlink (avec relations)
    """

    type_client = J_StarlinkTypeClientSerializer(read_only=True)
    nature_client_id = StarlinkClientNatureSerializer(read_only=True)
    # creer_par = J_AdminUserSerializer2(read_only=True)

    # --- nouveaux champs géographiques ---
    province_id = provincesSerializers(read_only=True)
    commune_id = communesSerializers(read_only=True)
    zone_id = zonesSerializers(read_only=True)
    colline_id = collinesSerializers(read_only=True)
    referral_source_id = I_StarlinkCanauxSerializer(read_only=True)
    sens_id = serializers.SerializerMethodField()
    canal_id = serializers.SerializerMethodField()

    class Meta:
        model = StarlinkClient
        fields = '__all__'
        expandable_fields = {
            # 'creer_par': J_AdminUserSerializer2,
            'type_client': J_StarlinkTypeClientSerializer,
            'nature_client_id': StarlinkClientNatureSerializer,
            'province_id': provincesSerializers,
            'commune_id': communesSerializers,
            'zone_id': zonesSerializers,
            'colline_id': collinesSerializers,
            'referral_source_id': I_StarlinkCanauxSerializer,
        }

    def get_sens_id(self, obj):
        if not obj.sens_id:
            return None
        try:
            from starlink_app.modules.starlink_contact_sens.models import starlink_contact_sens
            instance = starlink_contact_sens.objects.get(pk=obj.sens_id)
            return J_StarlinkContactSensSerializer(instance).data
        except Exception:
            return None

    def get_canal_id(self, obj):
        if not obj.canal_id:
            return None
        try:
            from starlink_app.modules.starlink_canaux.models import StarlinkCanaux
            instance = StarlinkCanaux.objects.get(pk=obj.canal_id)
            return I_StarlinkCanauxSerializer(instance).data
        except Exception:
            return None


def _generate_unique_nif():
    """Génère un NIF unique garanti (15 chiffres, format 000000000000001)"""
    max_client_id = StarlinkClient.objects.count()
    new_num = max_client_id + 1
    new_nif = str(new_num).zfill(15)

    while StarlinkClient.objects.filter(nif=new_nif).exists():
        new_num += 1
        new_nif = str(new_num).zfill(15)

    return new_nif


def _generate_telephone_from_id(client_id):
    """
    Génère le téléphone au format +257 suivi de l'ID du client,
    complété par des zéros à gauche sur 8 chiffres.
    Ex: id=15 -> +25700000015
    """
    return f"+257{str(client_id).zfill(8)}"


def _generate_unique_email():
    """Génère un email unique garanti"""
    while True:
        value = f"nc-{uuid.uuid4().hex[:10]}@non-communique.local"
        if not StarlinkClient.objects.filter(email=value).exists():
            return value


class I_StarlinkClientSerializer(serializers.ModelSerializer):
    """
    Serializer pour la création/modification des clients Starlink
    """

    class Meta:
        model = StarlinkClient
        fields = [
            'id', 'nom', 'type_client', 'telephone', 'email',
            'personne_contact', 'nature_client_id', 'nif', 'adresse',
            # --- nouveaux champs ---
            'province_id', 'commune_id', 'zone_id', 'colline_id',
            'sens_id', 'canal_id',
            'telephone_non_communique', 'email_non_communique', 'nif_non_communique',
            'reference_nom', 'reference_email', 'reference_telephone', 'is_active',
            'creer_par', 'referral_source_id'
        ]
        extra_kwargs = {
            'id': {'read_only': True},
            'nif': {
                'required': False,
                'allow_null': True,
                'allow_blank': True,
                'validators': [],
            },
            'telephone': {'required': False, 'allow_null': True, 'allow_blank': True},
            'email': {'required': False, 'allow_null': True, 'allow_blank': True},
            'creer_par': {'required': False, 'allow_null': True},
        }

    def validate_email(self, value):
        if value and not value.strip():
            return None
        return value.strip() if value else value

    def validate_telephone(self, value):
        # En update, le téléphone ne peut pas être modifié : on garde l'ancien
        if self.instance:
            return self.instance.telephone
        if value and not value.strip():
            return None
        return value.strip() if value else value

    def validate_nom(self, value):
        if value and not value.strip():
            raise serializers.ValidationError("Le nom ne peut pas être vide")
        return value.strip() if value else value

    def validate_nif(self, value):
        """Nettoyer le NIF et vérifier l'unicité (validation côté Django)"""
        # En update, le NIF ne peut pas être modifié : on garde l'ancien
        if self.instance:
            return self.instance.nif

        if not value or not value.strip():
            return None

        value = value.strip()

        if not value.isdigit():
            raise serializers.ValidationError("Le NIF doit contenir uniquement des chiffres.")

        if len(value) > 15:
            raise serializers.ValidationError("Le NIF ne doit pas dépasser 15 chiffres.")

        if StarlinkClient.objects.filter(nif=value).exists():
            raise serializers.ValidationError("Ce NIF existe déjà.")

        return value

    def validate(self, attrs):
        """
        - Création : génère un NIF si 'nif_non_communique' = 1.
          Le téléphone n'est PAS généré ici car il dépend de l'ID
          (généré uniquement après le save()) -> voir perform_create() dans la vue.
        - Mise à jour : le nif et le téléphone ne sont jamais modifiables,
          quelle que soit la valeur envoyée dans le payload.
        """
        is_update = self.instance is not None

        if not is_update:
            if attrs.get('nif_non_communique') == 1:
                attrs['nif'] = _generate_unique_nif()
        else:
            # Sécurité supplémentaire : on retire ces clés même si les
            # validate_<field> ci-dessus les ont déjà neutralisées.
            attrs.pop('nif', None)
            attrs.pop('telephone', None)
            attrs.pop('nif_non_communique', None)
            attrs.pop('telephone_non_communique', None)

        if attrs.get('email_non_communique') == 1:
            attrs['email'] = _generate_unique_email()

        return attrs

    def create(self, validated_data):
        """Création avec gestion de l'unicité (validation côté base de données)"""
        try:
            return super().create(validated_data)
        except IntegrityError as e:
            if 'nif' in str(e).lower() or 'duplicate key' in str(e).lower():
                raise serializers.ValidationError({
                    'nif': 'Ce NIF existe déjà.'
                })
            raise serializers.ValidationError({
                'non_field_errors': [f"Erreur de base de données: {str(e)}"]
            })

    def update(self, instance, validated_data):
        """Mise à jour avec gestion de l'unicité (validation côté base de données)"""
        try:
            return super().update(instance, validated_data)
        except IntegrityError as e:
            if 'nif' in str(e).lower() or 'duplicate key' in str(e).lower():
                raise serializers.ValidationError({
                    'nif': 'Ce NIF est déjà utilisé par un autre client.'
                })
            raise serializers.ValidationError({
                'non_field_errors': [f"Erreur de base de données: {str(e)}"]
            })


from gestionUtilisateur.modules.admin_user.models import admin_user_new
from localisation_app.modules.provinces.models import syst_provinces
from localisation_app.modules.communes.models import syst_communes
from localisation_app.modules.zones.models import syst_zones



from localisation_app.modules.provinces.serialisers import provinces_oldSerializers
from localisation_app.modules.communes.serialisers import exclure_communes_oldSerializers
from localisation_app.modules.zones.serialisers import zones_oldSerializers
from localisation_app.modules.collines.serialisers import collines_oldSerializers

class StarlinkClientReadSerializer(FlexFieldsModelSerializer):
    """
    Serializer optimisé pour la lecture seule (code contient la valeur de code_new)
    Inclut les kits, abonnements et service lines associés
    """
    utilisateur = serializers.SerializerMethodField()
    nombre_abo = serializers.IntegerField(read_only=True)
    type_client = J_StarlinkTypeClientSerializer(read_only=True)
    nature_client_id = StarlinkClientNatureSerializer(read_only=True)
    code = serializers.SerializerMethodField()
    kits_abonnements = serializers.SerializerMethodField()

    # --- champs géographiques (IntegerField → SerializerMethodField) ---
    province_id = serializers.SerializerMethodField()
    commune_id = serializers.SerializerMethodField()
    zone_id = serializers.SerializerMethodField()
    colline_id = serializers.SerializerMethodField()
    sens_id = serializers.SerializerMethodField()
    canal_id = serializers.SerializerMethodField()

    class Meta:
        model = StarlinkClient
        fields = [
            'id', 'nom', 'type_client', 'telephone', 'email',
            'code', 'personne_contact', 'nature_client_id',
            'nif', 'adresse', 'kits_abonnements', 'nombre_abo', 'utilisateur',
            'province_id', 'commune_id', 'zone_id', 'colline_id',
            'sens_id', 'canal_id',
            'telephone_non_communique', 'email_non_communique', 'nif_non_communique',
            'reference_nom', 'reference_email', 'reference_telephone',
            'creer_par', 'referral_source_id'
        ]
        read_only_fields = ['id', 'code', 'kits_abonnements', 'nombre_abo']
        expandable_fields = {
                    'province_id': provinces_oldSerializers,
                    'commune_id': exclure_communes_oldSerializers,
                    'colline_id': collines_oldSerializers,
                    'zone_id': zones_oldSerializers,
                }

    # def get_province_id(self, obj):
    #     if not obj.province_id:
    #         return None
    #     try:
    #         instance = syst_provinces.objects.get(pk=obj.province_id)
    #         return provincesSerializers(instance).data
    #     except syst_provinces.DoesNotExist:
    #         return None

    # def get_commune_id(self, obj):
    #     if not obj.commune_id:
    #         return None
    #     try:
    #         instance = syst_communes.objects.get(pk=obj.commune_id)
    #         return communesSerializers(instance).data
    #     except syst_communes.DoesNotExist:
    #         return None

    # def get_zone_id(self, obj):
    #     if not obj.zone_id:
    #         return None
    #     try:
    #         instance = syst_zones.objects.get(pk=obj.zone_id)
    #         return zonesSerializers(instance).data
    #     except syst_zones.DoesNotExist:
    #         return None

    # def get_colline_id(self, obj):
    #     if not obj.colline_id:
    #         return None
    #     try:
    #         from localisation_app.modules.collines.models import syst_collines
    #         instance = syst_collines.objects.get(pk=obj.colline_id)
    #         return collinesSerializers(instance).data
    #     except Exception:
    #         return None



    def get_sens_id(self, obj):
        if not obj.sens_id:
            return None
        try:
            from starlink_app.modules.starlink_contact_sens.models import starlink_contact_sens
            instance = starlink_contact_sens.objects.get(pk=obj.sens_id)
            return J_StarlinkContactSensSerializer(instance).data
        except Exception:
            return None

    def get_canal_id(self, obj):
        if not obj.canal_id:
            return None
        try:
            from starlink_app.modules.starlink_canaux.models import StarlinkCanaux
            instance = StarlinkCanaux.objects.get(pk=obj.canal_id)
            return I_StarlinkCanauxSerializer(instance).data
        except Exception:
            return None

    def get_utilisateur(self, obj):
        user = admin_user_new.objects.filter(client_id__id=int(obj.id)).first()

        if not user:
            return None

        return {
            'id': user.admin_id,
            'nom': user.nom,
            'prenom': user.prenom,
            'log_in': user.log_in,
            'email_pro': user.email_pro,
            'telephone': user.telephone,
            'photo': user.photo.url if user.photo else None,
            'date_create': user.date_create,
        }

    def get_code(self, obj):
        """
        Retourne la valeur de code_new dans le champ code
        """
        return obj.code_new if obj.code_new else obj.code

    def get_kits_abonnements(self, obj):
        """
        Retourne tous les kits, abonnements et service lines associés au client
        """
        kits_abonnements = StarlinkClientKitAbonnement.objects.filter(
            client_id=obj.id
        ).select_related('type_kit', 'type_abonnement', 'gestionnaire_id', 'gestionnaire_id__user_id')

        result = []
        for ka in kits_abonnements:
            gestionnaire_data = None
            if ka.gestionnaire_id:
                gestionnaire_data = {
                    'id': ka.gestionnaire_id.id,
                    'description': ka.gestionnaire_id.description,
                }
                if ka.gestionnaire_id.user_id:
                    gestionnaire_data['user'] = {
                        'id': ka.gestionnaire_id.user_id.admin_id,
                        'nom': ka.gestionnaire_id.user_id.nom,
                        'prenom': ka.gestionnaire_id.user_id.prenom,
                        'email': ka.gestionnaire_id.user_id.email_pro,
                    }

            result.append({
                'id': ka.id,
                'code_client': ka.code_client,
                'service_line': ka.service_line,
                'site': ka.site,
                'statut': ka.statut,
                'date_insertion': ka.date_insertion,
                'type_kit': StarlinkTypeKitSerializer(ka.type_kit).data if ka.type_kit else None,
                'type_abonnement': StarlinkTypeAbonnementSerializer(ka.type_abonnement).data if ka.type_abonnement else None,
                'gestionnaire': gestionnaire_data
            })

        return result
