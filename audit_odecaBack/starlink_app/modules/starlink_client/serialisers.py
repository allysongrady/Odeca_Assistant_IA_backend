from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer

from localisation_app.modules.collines.serialisers import collines_oldSerializers
from localisation_app.modules.communes.serialisers import communes_oldSerializers
from localisation_app.modules.zones.serialisers import zones_oldSerializers
from starlink_app.modules.starlink_canaux.serialisers import I_StarlinkCanauxSerializer
from starlink_app.modules.starlink_contact_sens.serialisers import J_StarlinkContactSensSerializer
from localisation_app.modules.provinces.serialisers import provinces_oldSerializers
from .models import StarlinkClient
from ..starlink_type_client.serialisers import J_StarlinkTypeClientSerializer
from ..starlink_client_nature.serialisers import StarlinkClientNatureSerializer
from ..starlink_client_kit_abonnement.models import StarlinkClientKitAbonnement
from ..starlink_type_kit.serialisers import StarlinkTypeKitSerializer
from ..starlink_type_abonnement.serialisers import StarlinkTypeAbonnementSerializer
# from gestionUtilisateur.modules.admin_user.serialisers import J_AdminUserSerializer2

class J_StarlinkClientSerializer(FlexFieldsModelSerializer):
    """
    Serializer pour la lecture des clients Starlink (avec relations)
    """
    
    type_client = J_StarlinkTypeClientSerializer(read_only=True)
    nature_client_id = StarlinkClientNatureSerializer(read_only=True)
    # creer_par = J_AdminUserSerializer2(read_only=True)

    # --- nouveaux champs géographiques ---
    province_id=provinces_oldSerializers(read_only=True)
    commune_id=communes_oldSerializers(read_only=True)
    zone_id=zones_oldSerializers(read_only=True)
    colline_id=collines_oldSerializers(read_only=True)
    sens_id=J_StarlinkContactSensSerializer(read_only=True)
    canal_id=I_StarlinkCanauxSerializer(read_only=True)
    
    class Meta:
        model = StarlinkClient
        fields = '__all__'
        expandable_fields = {
            # 'creer_par': J_AdminUserSerializer2,
            'type_client': J_StarlinkTypeClientSerializer,
            'nature_client_id': StarlinkClientNatureSerializer,
            'province_id': provinces_oldSerializers,
            'commune_id': communes_oldSerializers,
            'zone_id': zones_oldSerializers,
            'colline_id': collines_oldSerializers,
            'sens_id': J_StarlinkContactSensSerializer,
            'canal_id': I_StarlinkCanauxSerializer,
        }
        

from django.db import IntegrityError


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
            'reference_nom', 'reference_email', 'reference_telephone'
        ]
        extra_kwargs = {
            'id': {'read_only': True},
            'nif': {'required': False, 'allow_null': True, 'allow_blank': True},
        }
    
    def validate_email(self, value):
        if value and not value.strip():
            return None
        return value.strip() if value else value
    
    def validate_telephone(self, value):
        if value and not value.strip():
            return None
        return value.strip() if value else value
    
    def validate_nom(self, value):
        if value and not value.strip():
            raise serializers.ValidationError("Le nom ne peut pas être vide")
        return value.strip() if value else value
    
    def validate_nif(self, value):
        """Nettoyer le NIF et vérifier l'unicité (validation côté Django)"""
        if not value or not value.strip():
            return None
        
        # Nettoyer et normaliser (évite les doublons "AB123" vs "ab123")
        value = value.strip().upper()
        
        instance = self.instance
        if instance:
            exists = StarlinkClient.objects.filter(nif__iexact=value).exclude(pk=instance.pk).exists()
        else:
            exists = StarlinkClient.objects.filter(nif__iexact=value).exists()
        
        if exists:
            raise serializers.ValidationError("Ce NIF existe déjà.")
        
        return value
    
    def create(self, validated_data):
        """Création avec gestion de l'unicité (validation côté base de données)"""
        try:
            return super().create(validated_data)
        except IntegrityError as e:
            # Vérifier si l'erreur concerne le champ nif
            if 'nif' in str(e).lower() or 'duplicate key' in str(e).lower():
                raise serializers.ValidationError({
                    'nif': 'Ce NIF existe déjà.'
                })
            # Si c'est une autre erreur d'intégrité
            raise serializers.ValidationError({
                'non_field_errors': [f"Erreur de base de données: {str(e)}"]
            })
    
    def update(self, instance, validated_data):
        """Mise à jour avec gestion de l'unicité (validation côté base de données)"""
        try:
            return super().update(instance, validated_data)
        except IntegrityError as e:
            # Vérifier si l'erreur concerne le champ nif
            if 'nif' in str(e).lower() or 'duplicate key' in str(e).lower():
                raise serializers.ValidationError({
                    'nif': 'Ce NIF est déjà utilisé par un autre client.'
                })
            # Si c'est une autre erreur d'intégrité
            raise serializers.ValidationError({
                'non_field_errors': [f"Erreur de base de données: {str(e)}"]
            })

from gestionUtilisateur.modules.admin_user.models import admin_user_new
class StarlinkClientReadSerializer(FlexFieldsModelSerializer):
    """
    Serializer optimisé pour la lecture seule (code contient la valeur de code_new)
    Inclut les kits, abonnements et service lines associés
    """
    utilisateur = serializers.SerializerMethodField()
    nombre_abo = serializers.IntegerField(read_only=True)
    type_client = J_StarlinkTypeClientSerializer(read_only=True)
    nature_client_id = StarlinkClientNatureSerializer(read_only=True)
    code = serializers.SerializerMethodField()  # Utilise code_new comme valeur
    kits_abonnements = serializers.SerializerMethodField()

    # --- champs géographiques avec leurs serializers ---
    province_id = provinces_oldSerializers(read_only=True)
    commune_id = communes_oldSerializers(read_only=True)
    zone_id = zones_oldSerializers(read_only=True)
    colline_id = collines_oldSerializers(read_only=True)
    sens_id = J_StarlinkContactSensSerializer(read_only=True)
    canal_id = I_StarlinkCanauxSerializer(read_only=True)
    
    class Meta:
        model = StarlinkClient
        fields = [
            'id', 'nom', 'type_client', 'telephone', 'email', 
            'code', 'personne_contact', 'nature_client_id', 
            'nif', 'adresse', 'kits_abonnements', 'nombre_abo', 'utilisateur',
            # --- nouveaux champs ---
            'province_id', 'commune_id', 'zone_id', 'colline_id',
            'sens_id', 'canal_id',
            'telephone_non_communique', 'email_non_communique', 'nif_non_communique',
            'reference_nom', 'reference_email', 'reference_telephone',
            'creer_par',
        ]
        read_only_fields = ['id', 'code', 'kits_abonnements', 'nombre_abo']
    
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