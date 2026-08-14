# from rest_framework import serializers
# from rest_flex_fields import FlexFieldsModelSerializer
# from .models import StarlinkDeclaration
# from ..starlink_declaration_type.serialisers import J_StarlinkDeclarationTypeSerializer
# from ..starlink_declaration_statut.serialisers import J_StarlinkDeclarationStatutSerializer
# from ..starlink_client_kit_abonnement.serialisers import StarlinkClientKitAbonnementSerializer
# from ..starlink_client.serialisers import J_StarlinkClientSerializer
# from ..starlink_client_kit_abonnement.models import StarlinkClientKitAbonnement
# from gestionUtilisateur.modules.admin_user.models import admin_user_new
# from datetime import date
# import os
# from django.conf import settings
# from other_modules.email_config import *


# # def generate_code_declaration(declaration_type_id):
# #     """
# #     Génère un code unique : DECL-YYYYMMDD-{sequence 3 chiffres}
# #     Exemple : DECL-20260423-001, DECL-20260423-002
# #     """
# #     today = date.today().strftime('%Y%m%d')
# #     prefix = f"DECL-{today}-"
# #     count = StarlinkDeclaration.objects.filter(
# #         code_declaration__startswith=prefix
# #     ).count()
# #     return f"{prefix}{str(count + 1).zfill(3)}"

# from django.db import IntegrityError, transaction

# def generate_code_declaration(declaration_type_id):
#     today = date.today().strftime('%Y%m%d')
#     prefix = f"DECL-{today}-"

#     for i in range(1, 1000):
#         code = f"{prefix}{str(i).zfill(3)}"
#         if not StarlinkDeclaration.objects.filter(code_declaration=code).exists():
#             return code

#     raise Exception("Impossible de générer un code unique")

# # def save_declaration_file(uploaded_file, code_declaration):
# #     """Sauvegarde le fichier et retourne le chemin relatif"""
# #     ext = os.path.splitext(uploaded_file.name)[1]
# #     filename = f"{code_declaration}{ext}"
# #     relative_path = os.path.join('declarations', filename)
# #     absolute_path = os.path.join(settings.MEDIA_ROOT, relative_path)
# #     os.makedirs(os.path.dirname(absolute_path), exist_ok=True)
# #     with open(absolute_path, 'wb+') as f:
# #         for chunk in uploaded_file.chunks():
# #             f.write(chunk)
# #     return f"{settings.MEDIA_URL}{relative_path}"

# import os
# from django.conf import settings


# def save_declaration_file(uploaded_file, code_declaration):
#     """
#     Sauvegarde un fichier dans MEDIA_ROOT/declarations/
    
#     Retourne :
#     {
#         "relative_path": "/declarations/fichier.png",
#         "absolute_path": "/var/www/.../media/declarations/fichier.png"
#     }
#     """

#     ext = os.path.splitext(uploaded_file.name)[1]
#     filename = f"{code_declaration}{ext}"

#     # ✅ chemin relatif (DB / URL)
#     relative_path = os.path.join('declarations', filename)

#     # ✅ chemin absolu (physique serveur)
#     absolute_path = os.path.join(settings.MEDIA_ROOT, relative_path)

#     # ✅ créer dossier si inexistant
#     os.makedirs(os.path.dirname(absolute_path), exist_ok=True)

#     # ✅ sauvegarde physique
#     with open(absolute_path, 'wb+') as f:
#         for chunk in uploaded_file.chunks():
#             f.write(chunk)

#     return {
#         "relative_path": f"/{relative_path}",
#         "absolute_path": absolute_path
#     }


# class AdminUserSimpleSerializer(serializers.ModelSerializer):
#     """Serializer complet pour afficher toutes les infos de l'utilisateur"""
#     class Meta:
#         model = admin_user_new
#         fields = [
#             'admin_id', 'nom', 'prenom', 'log_in', 'email_pro', 'telephone',
#             'photo', 'profil_id', 'fonction_id', 'is_active', 'code_societe',
#             'is_superuser', 'date_create', 'color', 'client_id'
#         ]


# class KitWithClientSerializer(serializers.ModelSerializer):
#     """Serializer du kit avec les détails du client expandés"""
#     client_id = J_StarlinkClientSerializer(read_only=True)

#     class Meta:
#         model = StarlinkClientKitAbonnement
#         fields = '__all__'


# from gestionUtilisateur.modules.admin_user.serialisers import J_AdminUserSerializer2

# class J_StarlinkDeclarationSerializer(FlexFieldsModelSerializer):
#     """Serializer pour la lecture avec relations"""
#     declaration_type_id = J_StarlinkDeclarationTypeSerializer(read_only=True)
#     declaration_statut_id = J_StarlinkDeclarationStatutSerializer(read_only=True)
#     # user_id = AdminUserSimpleSerializer(read_only=True)
#     user_id = J_AdminUserSerializer2(read_only=True)
#     kit_id = KitWithClientSerializer(read_only=True)
#     nombre_reponses = serializers.SerializerMethodField()

#     class Meta:
#         model = StarlinkDeclaration
#         fields = '__all__'
#         expandable_fields = {
#             'declaration_type_id': J_StarlinkDeclarationTypeSerializer,
#             'declaration_statut_id': J_StarlinkDeclarationStatutSerializer,
#             'user_id': J_AdminUserSerializer2,
#             'created_by': AdminUserSimpleSerializer,
#             'kit_id': KitWithClientSerializer,
#         }

#     def get_nombre_reponses(self, obj):
#         return obj.reponses.count()

# from django.utils import timezone

# class I_StarlinkDeclarationSerializer(serializers.ModelSerializer):
#     """Serializer pour la création/modification"""
#     # Champ virtuel pour recevoir le fichier uploadé (non stocké en DB)
#     docu_file = serializers.FileField(write_only=True, required=False, allow_null=True)

#     class Meta:
#         model = StarlinkDeclaration
#         fields = [
#             'id', 'declaration_type_id', 'sujet', 'declaration_statut_id',
#             'commentaire', 'user_id', 'date_creation', 'code_declaration',
#             'docu_path', 'docu_file', 'kit_id','created_by'
#         ]
#         extra_kwargs = {
#             'id': {'read_only': True},
#             'date_creation': {'read_only': True},
#             'code_declaration': {'read_only': True},  # généré automatiquement
#             'docu_path': {'read_only': True},          # rempli automatiquement via docu_file
#             'kit_id': {'required': False, 'allow_null': True},
#         }

    
#     #==============================================================================   
#     def create(self, validated_data):
#         uploaded_file = validated_data.pop('docu_file', None)

#         # ── Génération code déclaration ───────────────────────────────────────
#         type_id = validated_data.get('declaration_type_id')
#         type_pk = type_id.pk if hasattr(type_id, 'pk') else type_id
#         validated_data['code_declaration'] = generate_code_declaration(type_pk)

#         # ── Sauvegarde fichier ────────────────────────────────────────────────
#         if uploaded_file:
#             attachment_data = save_declaration_file(
#                 uploaded_file,
#                 validated_data['code_declaration']
#             )
#             validated_data['docu_path'] = attachment_data["relative_path"]

#         # ── Création objet en DB ──────────────────────────────────────────────
#         reponse = super().create(validated_data)

#         # ── Infos client ──────────────────────────────────────────────────────
#         emailClient = reponse.kit_id.client_id if reponse.kit_id else None
#         clientEmail = emailClient.email        if emailClient else None
#         clientTel   = emailClient.telephone    if emailClient else None

#         PRENOM_CLIENT = emailClient.nom if emailClient else None

#         PERSONNE_CONTACT = (
#             emailClient.personne_contact
#             if emailClient and emailClient.personne_contact
#             else None
#         )
#         PERSONNE_CONTACT_NOM = (
#             f"{PERSONNE_CONTACT} - {PRENOM_CLIENT}"
#             if PERSONNE_CONTACT and PRENOM_CLIENT
#             else PRENOM_CLIENT
#         )
#         # ── Infos User ──────────────────────────────────────────────────────
#         emailClient_1 = reponse.user_id if reponse.user_id else None
#         clientEmail_1 = emailClient_1.email_pro        if emailClient_1 else None
#         clientTel_1   = emailClient_1.telephone    if emailClient_1 else None
        
#         PRENOM_CLIENT_1 = emailClient_1.nom if emailClient_1 else None
#         PERSONNE_CONTACT_1 = (
#             emailClient_1.telephone
#             if emailClient_1 and emailClient_1.telephone
#             else None
#         )
        
#         PERSONNE_CONTACT_NOM_1 = PRENOM_CLIENT_1
# #========================================================================
#         NUMERO_TICKET    = f"#{reponse.id:04d}"
#         code_declaration = reponse.code_declaration
#         type_demande     = (
#             reponse.declaration_type_id.description
#             if reponse.declaration_type_id else None
#         )
#         object_email = type_demande or f"Ticket {NUMERO_TICKET}"

#         # ── Template selon qui crée ───────────────────────────────────────────
#         # user_id absent = côté client, présent = côté Mediabox
#         DATE_OUVERTURE=None
#         if not validated_data.get("created_by"):
#             # client envois a mediabox (suport)
#             template = "starlink_declaration_reponse_resolution_ticket.html"
#             DATE_OUVERTURE=reponse.date_creation.strftime("%d/%m/%Y %H:%M:%S") if reponse.date_creation else None
           
#         else:
#             template = "starlink_declaration_reponse_creation_ticket_01.html"

#         # ── Destinataires (filtrer les None) ──────────────────────────────────
#         tous_emails = [
#             clientEmail_1,
#             'alexis@mediabox.bi',
#             'starlink_client_support@mediabox.bi',
#             'christa@mediabox.bi',
#             # 'bimotiva1@mediabox.bi',
#         ] 

      
#         for email in tous_emails:
#         # ── Contexte email ────────────────────────────────────────────────────
#         # send_email_auto supporte les Django File objects directement
#         # donc on passe uploaded_file tel quel (pas besoin du chemin absolu)
#             context = {
#                 'SUBJECT':              object_email,
#                 'EMAIL':                email,        # send_email_auto gère les listes
#                 'SUJET_TICKET':         object_email,
#                 'CODE_DECLARATION':     code_declaration,
#                 'CC':                   [],                 # déjà tous dans EMAIL
#                 'CONTACT':              "(+257) 76 126 000",
#                 'STATUS': (
#                     reponse.declaration_statut_id.description
#                     if reponse.declaration_statut_id else None
#                 ),
#                 'PERSONNE_CONTACT_NOM': PERSONNE_CONTACT_NOM_1,
#                 'PRENOM_CLIENT':        PRENOM_CLIENT_1,
#                 'PERSONNE_CONTACT':     PERSONNE_CONTACT,
#                 'TYPE_DEMANDE':         type_demande,
#                 'TEL_CLIENT':           clientTel_1,
#                 'EMAIL_CLIENT':         clientEmail_1,
#                 'DATE_OUVERTURE':         DATE_OUVERTURE,
#                 'DATE_CREATION':        reponse.date_creation.strftime("%d/%m/%Y %H:%M:%S"),
#                 'NUMERO_TICKET':        NUMERO_TICKET,
#                 'DESCRIPTION':          reponse.commentaire,
#                 'SOLUTION':             reponse.commentaire,
#                 'TEMPLATE':             template,
#                 'ATTACHMENT':           uploaded_file,      # Django File — supporté par send_email_auto
#                 'YEAR':                 timezone.now().year,
#             }
            
       

#             try:
#                 send_email_auto(context)
#             except Exception as e:
#                 print(f"[ERREUR EMAIL] {code_declaration} : {e}")

#         return reponse
#     #==============================================================================   
#     #==============================================================================   

#     def update(self, instance, validated_data):
#         uploaded_file = validated_data.pop('docu_file', None)
#         if uploaded_file:
#             code = instance.code_declaration or generate_code_declaration(
#                 instance.declaration_type_id.pk
#             )
#             validated_data['docu_path'] = save_declaration_file(uploaded_file, code)
#         return super().update(instance, validated_data)

from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer

from starlink_app.modules.starlink_declaration_service.serialisers import J_StarlinkDeclarationServiceSerializer
from .models import StarlinkDeclaration
from ..starlink_declaration_type.serialisers import J_StarlinkDeclarationTypeSerializer
from ..starlink_declaration_statut.serialisers import J_StarlinkDeclarationStatutSerializer
from ..starlink_client_kit_abonnement.serialisers import StarlinkClientKitAbonnementSerializer
from ..starlink_client.serialisers import J_StarlinkClientSerializer
from ..starlink_client_kit_abonnement.models import StarlinkClientKitAbonnement
from gestionUtilisateur.modules.admin_user.models import admin_user_new
from datetime import date
import os
from django.conf import settings
from other_modules.email_config import *


# def generate_code_declaration(declaration_type_id):
#     """
#     Génère un code unique : DECL-YYYYMMDD-{sequence 3 chiffres}
#     Exemple : DECL-20260423-001, DECL-20260423-002
#     """
#     today = date.today().strftime('%Y%m%d')
#     prefix = f"DECL-{today}-"
#     count = StarlinkDeclaration.objects.filter(
#         code_declaration__startswith=prefix
#     ).count()
#     return f"{prefix}{str(count + 1).zfill(3)}"

from django.db import IntegrityError, transaction

def generate_code_declaration(declaration_type_id):
    today = date.today().strftime('%Y%m%d')
    prefix = f"DECL-{today}-"

    for i in range(1, 1000):
        code = f"{prefix}{str(i).zfill(3)}"
        if not StarlinkDeclaration.objects.filter(code_declaration=code).exists():
            return code

    raise Exception("Impossible de générer un code unique")

# def save_declaration_file(uploaded_file, code_declaration):
#     """Sauvegarde le fichier et retourne le chemin relatif"""
#     ext = os.path.splitext(uploaded_file.name)[1]
#     filename = f"{code_declaration}{ext}"
#     relative_path = os.path.join('declarations', filename)
#     absolute_path = os.path.join(settings.MEDIA_ROOT, relative_path)
#     os.makedirs(os.path.dirname(absolute_path), exist_ok=True)
#     with open(absolute_path, 'wb+') as f:
#         for chunk in uploaded_file.chunks():
#             f.write(chunk)
#     return f"{settings.MEDIA_URL}{relative_path}"

import os
from django.conf import settings


def save_declaration_file(uploaded_file, code_declaration):
    """
    Sauvegarde un fichier dans MEDIA_ROOT/declarations/
    
    Retourne :
    {
        "relative_path": "/declarations/fichier.png",
        "absolute_path": "/var/www/.../media/declarations/fichier.png"
    }
    """

    ext = os.path.splitext(uploaded_file.name)[1]
    filename = f"{code_declaration}{ext}"

    # ✅ chemin relatif (DB / URL)
    relative_path = os.path.join('declarations', filename)

    # ✅ chemin absolu (physique serveur)
    absolute_path = os.path.join(settings.MEDIA_ROOT, relative_path)

    # ✅ créer dossier si inexistant
    os.makedirs(os.path.dirname(absolute_path), exist_ok=True)

    # ✅ sauvegarde physique
    with open(absolute_path, 'wb+') as f:
        for chunk in uploaded_file.chunks():
            f.write(chunk)

    return {
        "relative_path": f"/{relative_path}",
        "absolute_path": absolute_path
    }


class AdminUserSimpleSerializer(serializers.ModelSerializer):
    """Serializer complet pour afficher toutes les infos de l'utilisateur"""
    class Meta:
        model = admin_user_new
        fields = [
            'admin_id', 'nom', 'prenom', 'log_in', 'email_pro', 'telephone',
            'photo', 'profil_id', 'fonction_id', 'is_active', 'code_societe',
            'is_superuser', 'date_create', 'color', 'client_id'
        ]


class KitWithClientSerializer(serializers.ModelSerializer):
    """Serializer du kit avec les détails du client expandés"""
    client_id = J_StarlinkClientSerializer(read_only=True)

    class Meta:
        model = StarlinkClientKitAbonnement
        fields = '__all__'


from gestionUtilisateur.modules.admin_user.serialisers import J_AdminUserSerializer2


from django.utils import timezone

from ..starlink_declaration_sites.models import StarlinkDeclarationSites
from ..starlink_declaration_images.models import StarlinkDeclarationImages


class J_StarlinkDeclarationSerializer(FlexFieldsModelSerializer):
    """Serializer pour la lecture avec relations"""
    declaration_type_id = J_StarlinkDeclarationTypeSerializer(read_only=True)
    declaration_statut_id = J_StarlinkDeclarationStatutSerializer(read_only=True)
    # user_id = AdminUserSimpleSerializer(read_only=True)
    user_id = J_AdminUserSerializer2(read_only=True)
    kit_id = KitWithClientSerializer(read_only=True)
    service_id = J_StarlinkDeclarationServiceSerializer(read_only=True)
    nombre_reponses = serializers.SerializerMethodField()
    declaration_images = serializers.SerializerMethodField()
    declaration_sites = serializers.SerializerMethodField()
    

    class Meta:
        model = StarlinkDeclaration
        fields = '__all__'
        expandable_fields = {
            'declaration_type_id': J_StarlinkDeclarationTypeSerializer,
            'declaration_statut_id': J_StarlinkDeclarationStatutSerializer,
            'user_id': J_AdminUserSerializer2,
            'created_by': AdminUserSimpleSerializer,
            'kit_id': KitWithClientSerializer,
            'service_id': J_StarlinkDeclarationServiceSerializer,
        }

    def get_nombre_reponses(self, obj):
        return obj.reponses.count()
    def get_declaration_sites(self, obj):
        sites = StarlinkDeclarationSites.objects.filter(declaration_id=obj.id)
        data = []
        for item in sites:
            data.append({
                'id': item.id,
                'declaration_id': item.declaration_id_id,
                'site_id': item.site_id_id if getattr(item, 'site_id_id', None) is not None else None,
            })
        return data

    def get_declaration_images(self, obj):
        from ..starlink_declaration_images.serialisers import I_StarlinkDeclarationImagesSerializer
        
        # ⚠️ related_name inconnu -> requête directe pour être sûr que ça fonctionne
        images = StarlinkDeclarationImages.objects.filter(declaration_id=obj.id)
        return I_StarlinkDeclarationImagesSerializer(images, many=True).data
           


# class I_StarlinkDeclarationSerializer(serializers.ModelSerializer):
#     """Serializer pour la création/modification"""
#     # Champ virtuel pour recevoir le fichier uploadé (non stocké en DB)
#     docu_file = serializers.FileField(write_only=True, required=False, allow_null=True)

#     class Meta:
#         model = StarlinkDeclaration
#         fields = [
#             'id', 'declaration_type_id', 'sujet', 'declaration_statut_id',
#             'commentaire', 'user_id', 'date_creation', 'code_declaration',
#             'docu_path', 'docu_file', 'kit_id','created_by'
#         ]
#         extra_kwargs = {
#             'id': {'read_only': True},
#             'date_creation': {'read_only': True},
#             'code_declaration': {'read_only': True},  # généré automatiquement
#             'docu_path': {'read_only': True},          # rempli automatiquement via docu_file
#             'kit_id': {'required': False, 'allow_null': True},
#         }

    
#     #==============================================================================   
# #     def create(self, validated_data):
# #         uploaded_file = validated_data.pop('docu_file', None)

# #         # ── Génération code déclaration ───────────────────────────────────────
# #         type_id = validated_data.get('declaration_type_id')
# #         type_pk = type_id.pk if hasattr(type_id, 'pk') else type_id
# #         validated_data['code_declaration'] = generate_code_declaration(type_pk)

# #         # ── Sauvegarde fichier ────────────────────────────────────────────────
# #         if uploaded_file:
# #             attachment_data = save_declaration_file(
# #                 uploaded_file,
# #                 validated_data['code_declaration']
# #             )
# #             validated_data['docu_path'] = attachment_data["relative_path"]

# #         # ── Création objet en DB ──────────────────────────────────────────────
# #          # ── Récupérer les données relationnelles ──────────────────────────────
# #         declaration_site_data = validated_data.pop('declaration_site', [])
# #         declaration_image_data = validated_data.pop('declaration_image', [])
       
# #         reponse = super().create(validated_data)
# #         # ── Traitement des sites ──────────────────────────────────────────────
# #         if declaration_site_data:
# #             for site_item in declaration_site_data:
# #                 # Si c'est un objet avec site_id, extraire l'ID
# #                 if isinstance(site_item, dict) and 'site_id' in site_item:
# #                     site_id = site_item['site_id']
# #                 else:
# #                     site_id = site_item  # Si c'est déjà un ID direct
                    
# #                 StarlinkDeclarationSites.objects.create(
# #                     declaration_id=reponse,
# #                     site_id_id=site_id
# #                 )
        
# #         # ── Traitement des images ──────────────────────────────────────────────
# #         if declaration_image_data:
# #             for image_item in declaration_image_data:
# #                 # Si c'est un objet avec 'image' (File) ou 'docu_path'
# #                 if isinstance(image_item, dict):
# #                     # Cas 1: L'image est dans la clé 'image' (frontend)
# #                     if 'image' in image_item and hasattr(image_item['image'], 'name'):
# #                         image_file = image_item['image']
# #                         # Sauvegarder l'image
                        
# #                         StarlinkDeclarationImages.objects.create(
# #                             declaration_id=reponse,
# #                             image=image_file
# #                         )
# #                     # Cas 2: L'image est dans la clé 'docu_path' (backend)
# #                     elif 'docu_path' in image_item:
# #                         StarlinkDeclarationImages.objects.create(
# #                             declaration_id=reponse,
# #                             image=image_item['docu_path']
# #                         )
# #                 # Cas 3: C'est déjà un chemin direct
# #                 elif isinstance(image_item, str):
# #                     StarlinkDeclarationImages.objects.create(
# #                         declaration_id=reponse,
# #                         image=image_item
# #                     )

# #         # ── Infos client ──────────────────────────────────────────────────────
# #         emailClient = reponse.kit_id.client_id if reponse.kit_id else None
# #         clientEmail = emailClient.email        if emailClient else None
# #         clientTel   = emailClient.telephone    if emailClient else None

# #         PRENOM_CLIENT = emailClient.nom if emailClient else None

# #         PERSONNE_CONTACT = (
# #             emailClient.personne_contact
# #             if emailClient and emailClient.personne_contact
# #             else None
# #         )
# #         PERSONNE_CONTACT_NOM = (
# #             f"{PERSONNE_CONTACT} - {PRENOM_CLIENT}"
# #             if PERSONNE_CONTACT and PRENOM_CLIENT
# #             else PRENOM_CLIENT
# #         )
# #         # ── Infos User ──────────────────────────────────────────────────────
# #         emailClient_1 = reponse.user_id if reponse.user_id else None
# #         clientEmail_1 = emailClient_1.email_pro        if emailClient_1 else None
# #         clientTel_1   = emailClient_1.telephone    if emailClient_1 else None
        
# #         PRENOM_CLIENT_1 = emailClient_1.nom if emailClient_1 else None
# #         PERSONNE_CONTACT_1 = (
# #             emailClient_1.telephone
# #             if emailClient_1 and emailClient_1.telephone
# #             else None
# #         )
        
# #         PERSONNE_CONTACT_NOM_1 = PRENOM_CLIENT_1
# # #========================================================================
# #         NUMERO_TICKET    = f"#{reponse.id:04d}"
# #         code_declaration = reponse.code_declaration
# #         type_demande     = (
# #             reponse.declaration_type_id.description
# #             if reponse.declaration_type_id else None
# #         )
# #         object_email = type_demande or f"Ticket {NUMERO_TICKET}"

# #         # ── Template selon qui crée ───────────────────────────────────────────
# #         # user_id absent = côté client, présent = côté Mediabox
# #         DATE_OUVERTURE=None
# #         if not validated_data.get("created_by"):
# #             # client envois a mediabox (suport)
# #             template = "starlink_declaration_reponse_resolution_ticket.html"
# #             DATE_OUVERTURE=reponse.date_creation.strftime("%d/%m/%Y %H:%M:%S") if reponse.date_creation else None
           
# #         else:
# #             template = "starlink_declaration_reponse_creation_ticket_01.html"

# #         # ── Destinataires (filtrer les None) ──────────────────────────────────
# #         tous_emails = [
# #             # clientEmail_1,
# #             # 'alexis@mediabox.bi',
# #             # 'starlink_client_support@mediabox.bi',
# #             'christa@mediabox.bi',
# #             # 'bimotiva1@mediabox.bi',
# #         ] 

      
# #         for email in tous_emails:
# #         # ── Contexte email ────────────────────────────────────────────────────
# #         # send_email_auto supporte les Django File objects directement
# #         # donc on passe uploaded_file tel quel (pas besoin du chemin absolu)
# #             context = {
# #                 'SUBJECT':              object_email,
# #                 'EMAIL':                email,        # send_email_auto gère les listes
# #                 'SUJET_TICKET':         object_email,
# #                 'CODE_DECLARATION':     code_declaration,
# #                 'CC':                   [],                 # déjà tous dans EMAIL
# #                 'CONTACT':              "(+257) 76 126 000",
# #                 'STATUS': (
# #                     reponse.declaration_statut_id.description
# #                     if reponse.declaration_statut_id else None
# #                 ),
# #                 'PERSONNE_CONTACT_NOM': PERSONNE_CONTACT_NOM_1,
# #                 'PRENOM_CLIENT':        PRENOM_CLIENT_1,
# #                 'PERSONNE_CONTACT':     PERSONNE_CONTACT,
# #                 'TYPE_DEMANDE':         type_demande,
# #                 'TEL_CLIENT':           clientTel_1,
# #                 'EMAIL_CLIENT':         clientEmail_1,
# #                 'DATE_OUVERTURE':         DATE_OUVERTURE,
# #                 'DATE_CREATION':        reponse.date_creation.strftime("%d/%m/%Y %H:%M:%S"),
# #                 'NUMERO_TICKET':        NUMERO_TICKET,
# #                 'DESCRIPTION':          reponse.commentaire,
# #                 'SOLUTION':             reponse.commentaire,
# #                 'TEMPLATE':             template,
# #                 'ATTACHMENT':           uploaded_file,      # Django File — supporté par send_email_auto
# #                 'YEAR':                 timezone.now().year,
# #             }
            
       

# #             try:
# #                 send_email_auto(context)
# #             except Exception as e:
# #                 print(f"[ERREUR EMAIL] {code_declaration} : {e}")

# #         return reponse
    
#     # def create(self, validated_data):
#     #     uploaded_file = validated_data.pop('docu_file', None)

#     #     # ── Génération code déclaration ───────────────────────────────────────
#     #     type_id = validated_data.get('declaration_type_id')
#     #     type_pk = type_id.pk if hasattr(type_id, 'pk') else type_id
#     #     validated_data['code_declaration'] = generate_code_declaration(type_pk)

#     #     # ── Sauvegarde fichier ────────────────────────────────────────────────
#     #     if uploaded_file:
#     #         attachment_data = save_declaration_file(
#     #             uploaded_file,
#     #             validated_data['code_declaration']
#     #         )
#     #         validated_data['docu_path'] = attachment_data["relative_path"]

#     #     # ── Récupérer les données relationnelles ──────────────────────────────
#     #     declaration_site_data = validated_data.pop('declaration_site', [])
#     #     declaration_image_data = validated_data.pop('declaration_image', [])

#     #     # ── Création objet en DB ──────────────────────────────────────────────
#     #     reponse = super().create(validated_data)

#     #     # ── Traitement des sites ──────────────────────────────────────────────
#     #     if declaration_site_data:
#     #         for site_item in declaration_site_data:
#     #             site_id = None

#     #             # Cas 1: dict avec clé 'site_id' (JSON classique OU multipart parsé par DRF)
#     #             if isinstance(site_item, dict) and 'site_id' in site_item:
#     #                 site_id = site_item['site_id']
#     #             # Cas 2: déjà un ID direct (int ou string numérique)
#     #             elif isinstance(site_item, (int, str)):
#     #                 site_id = site_item
#     #             else:
#     #                 print(f"[WARN] declaration_site : format inattendu ignoré -> {site_item!r}")
#     #                 continue

#     #             # Multipart envoie tout en string -> caster proprement
#     #             try:
#     #                 site_id = int(site_id)
#     #             except (TypeError, ValueError):
#     #                 print(f"[WARN] declaration_site : site_id invalide ignoré -> {site_id!r}")
#     #                 continue

#     #             StarlinkDeclarationSites.objects.create(
#     #                 declaration_id=reponse,
#     #                 site_id_id=site_id
#     #             )

#     #     # ── Traitement des images ──────────────────────────────────────────────
#     #     if declaration_image_data:
#     #         for image_item in declaration_image_data:
#     #             # Cas 1: dict avec 'image' -> fichier Django (File/UploadedFile)
#     #             if isinstance(image_item, dict) and 'image' in image_item and hasattr(image_item['image'], 'name'):
#     #                 StarlinkDeclarationImages.objects.create(
#     #                     declaration_id=reponse,
#     #                     image=image_item['image']
#     #                 )
#     #             # Cas 2: dict avec 'docu_path' -> chemin déjà connu côté backend
#     #             elif isinstance(image_item, dict) and 'docu_path' in image_item:
#     #                 StarlinkDeclarationImages.objects.create(
#     #                     declaration_id=reponse,
#     #                     image=image_item['docu_path']
#     #                 )
#     #             # Cas 3: fichier Django direct (pas encapsulé dans un dict)
#     #             elif hasattr(image_item, 'name') and hasattr(image_item, 'read'):
#     #                 StarlinkDeclarationImages.objects.create(
#     #                     declaration_id=reponse,
#     #                     image=image_item
#     #                 )
#     #             # Cas 4: chemin direct sous forme de string
#     #             elif isinstance(image_item, str):
#     #                 StarlinkDeclarationImages.objects.create(
#     #                     declaration_id=reponse,
#     #                     image=image_item
#     #                 )
#     #             else:
#     #                 print(f"[WARN] declaration_image : format inattendu ignoré -> {image_item!r}")

#     #     # ── Infos client ──────────────────────────────────────────────────────
#     #     emailClient = reponse.kit_id.client_id if reponse.kit_id else None
#     #     clientEmail = emailClient.email        if emailClient else None
#     #     clientTel   = emailClient.telephone    if emailClient else None

#     #     PRENOM_CLIENT = emailClient.nom if emailClient else None

#     #     PERSONNE_CONTACT = (
#     #         emailClient.personne_contact
#     #         if emailClient and emailClient.personne_contact
#     #         else None
#     #     )
#     #     PERSONNE_CONTACT_NOM = (
#     #         f"{PERSONNE_CONTACT} - {PRENOM_CLIENT}"
#     #         if PERSONNE_CONTACT and PRENOM_CLIENT
#     #         else PRENOM_CLIENT
#     #     )
#     #     # ── Infos User ──────────────────────────────────────────────────────
#     #     emailClient_1 = reponse.user_id if reponse.user_id else None
#     #     clientEmail_1 = emailClient_1.email_pro        if emailClient_1 else None
#     #     clientTel_1   = emailClient_1.telephone    if emailClient_1 else None

#     #     PRENOM_CLIENT_1 = emailClient_1.nom if emailClient_1 else None
#     #     PERSONNE_CONTACT_1 = (
#     #         emailClient_1.telephone
#     #         if emailClient_1 and emailClient_1.telephone
#     #         else None
#     #     )

#     #     PERSONNE_CONTACT_NOM_1 = PRENOM_CLIENT_1
#     #     #========================================================================
#     #     NUMERO_TICKET    = f"#{reponse.id:04d}"
#     #     code_declaration = reponse.code_declaration
#     #     type_demande     = (
#     #         reponse.declaration_type_id.description
#     #         if reponse.declaration_type_id else None
#     #     )
#     #     object_email = type_demande or f"Ticket {NUMERO_TICKET}"

#     #     # ── Template selon qui crée ───────────────────────────────────────────
#     #     # user_id absent = côté client, présent = côté Mediabox
#     #     DATE_OUVERTURE = None
#     #     if not validated_data.get("created_by"):
#     #         # client envois a mediabox (suport)
#     #         template = "starlink_declaration_reponse_resolution_ticket.html"
#     #         DATE_OUVERTURE = reponse.date_creation.strftime("%d/%m/%Y %H:%M:%S") if reponse.date_creation else None

#     #     else:
#     #         template = "starlink_declaration_reponse_creation_ticket_01.html"

#     #     # ── Destinataires (filtrer les None) ──────────────────────────────────
#     #     tous_emails = [
#     #         # clientEmail_1,
#     #         # 'alexis@mediabox.bi',
#     #         # 'starlink_client_support@mediabox.bi',
#     #         'christa@mediabox.bi',
#     #         # 'bimotiva1@mediabox.bi',
#     #     ]

#     #     for email in tous_emails:
#     #         # ── Contexte email ────────────────────────────────────────────────
#     #         context = {
#     #             'SUBJECT':              object_email,
#     #             'EMAIL':                email,
#     #             'SUJET_TICKET':         object_email,
#     #             'CODE_DECLARATION':     code_declaration,
#     #             'CC':                   [],
#     #             'CONTACT':              "(+257) 76 126 000",
#     #             'STATUS': (
#     #                 reponse.declaration_statut_id.description
#     #                 if reponse.declaration_statut_id else None
#     #             ),
#     #             'PERSONNE_CONTACT_NOM': PERSONNE_CONTACT_NOM_1,
#     #             'PRENOM_CLIENT':        PRENOM_CLIENT_1,
#     #             'PERSONNE_CONTACT':     PERSONNE_CONTACT,
#     #             'TYPE_DEMANDE':         type_demande,
#     #             'TEL_CLIENT':           clientTel_1,
#     #             'EMAIL_CLIENT':         clientEmail_1,
#     #             'DATE_OUVERTURE':       DATE_OUVERTURE,
#     #             'DATE_CREATION':        reponse.date_creation.strftime("%d/%m/%Y %H:%M:%S"),
#     #             'NUMERO_TICKET':        NUMERO_TICKET,
#     #             'DESCRIPTION':          reponse.commentaire,
#     #             'SOLUTION':             reponse.commentaire,
#     #             'TEMPLATE':             template,
#     #             'ATTACHMENT':           uploaded_file,
#     #             'YEAR':                 timezone.now().year,
#     #         }

#     #         try:
#     #             send_email_auto(context)
#     #         except Exception as e:
#     #             print(f"[ERREUR EMAIL] {code_declaration} : {e}")

#     #     return reponse
    
#     def create(self, validated_data):
#         uploaded_file = validated_data.pop('docu_file', None)

#         # ── Génération code déclaration ───────────────────────────────────────
#         # ✅ CORRECTION : declaration_type_id est un objet, pas un entier
#         type_id = validated_data.get('declaration_type_id')
        
#         # Récupérer le PK de l'objet
#         if isinstance(type_id, int):
#             type_pk = type_id
#         else:
#             type_pk = type_id.pk  # C'est un objet ForeignKey
        
#         validated_data['code_declaration'] = generate_code_declaration(type_pk)

#         # ── Sauvegarde fichier ────────────────────────────────────────────────
#         if uploaded_file:
#             attachment_data = save_declaration_file(
#                 uploaded_file,
#                 validated_data['code_declaration']
#             )
#             validated_data['docu_path'] = attachment_data["relative_path"]

#         # ── Récupérer les données relationnelles ──────────────────────────────
#         declaration_site_data = validated_data.pop('declaration_site', [])
#         declaration_image_data = validated_data.pop('declaration_image', [])

#         # ── Création objet en DB ──────────────────────────────────────────────
#         reponse = super().create(validated_data)

#         # ── Traitement des sites ──────────────────────────────────────────────
#         declaration_site_ids = getattr(self, '_declaration_site_ids', [])
#         if declaration_site_ids:
#             for site_id in declaration_site_ids:
#                 try:
#                     StarlinkDeclarationSites.objects.create(
#                         declaration_id=reponse,
#                         site_id_id=int(site_id)
#                     )
#                     print(f"✅ Site {site_id} ajouté")
#                 except Exception as e:
#                     print(f"❌ Erreur site {site_id}: {e}")

#         # ── Traitement des images ──────────────────────────────────────────────
#         declaration_images = getattr(self, '_declaration_images', [])
#         if declaration_images:
#             for image_file in declaration_images:
#                 try:
#                     if hasattr(image_file, 'name'):
#                         StarlinkDeclarationImages.objects.create(
#                             declaration_id=reponse,
#                             image=image_file
#                         )
#                         print(f"✅ Image {image_file.name} ajoutée")
#                 except Exception as e:
#                     print(f"❌ Erreur image: {e}")

#         # ── Infos client ──────────────────────────────────────────────────────
#         emailClient = reponse.kit_id.client_id if reponse.kit_id else None
#         clientEmail = emailClient.email if emailClient else None
#         clientTel = emailClient.telephone if emailClient else None

#         PRENOM_CLIENT = emailClient.nom if emailClient else None

#         PERSONNE_CONTACT = (
#             emailClient.personne_contact
#             if emailClient and emailClient.personne_contact
#             else None
#         )
#         PERSONNE_CONTACT_NOM = (
#             f"{PERSONNE_CONTACT} - {PRENOM_CLIENT}"
#             if PERSONNE_CONTACT and PRENOM_CLIENT
#             else PRENOM_CLIENT
#         )
        
#         # ── Infos User ──────────────────────────────────────────────────────
#         emailClient_1 = reponse.user_id if reponse.user_id else None
#         clientEmail_1 = emailClient_1.email_pro if emailClient_1 else None
#         clientTel_1 = emailClient_1.telephone if emailClient_1 else None

#         PRENOM_CLIENT_1 = emailClient_1.nom if emailClient_1 else None
#         PERSONNE_CONTACT_1 = (
#             emailClient_1.telephone
#             if emailClient_1 and emailClient_1.telephone
#             else None
#         )

#         PERSONNE_CONTACT_NOM_1 = PRENOM_CLIENT_1
        
#         #========================================================================
#         NUMERO_TICKET = f"#{reponse.id:04d}"
#         code_declaration = reponse.code_declaration
#         type_demande = (
#             reponse.declaration_type_id.description
#             if reponse.declaration_type_id else None
#         )
#         object_email = type_demande or f"Ticket {NUMERO_TICKET}"

#         # ── Template selon qui crée ───────────────────────────────────────────
#         DATE_OUVERTURE = None
#         if not validated_data.get("created_by"):
#             template = "starlink_declaration_reponse_resolution_ticket.html"
#             DATE_OUVERTURE = reponse.date_creation.strftime("%d/%m/%Y %H:%M:%S") if reponse.date_creation else None
#         else:
#             template = "starlink_declaration_reponse_creation_ticket_01.html"

#         # ── Destinataires ──────────────────────────────────────────────────
#         tous_emails = [
#             'christa@mediabox.bi',
#         ]

#         for email in tous_emails:
#             context = {
#                 'SUBJECT': object_email,
#                 'EMAIL': email,
#                 'SUJET_TICKET': object_email,
#                 'CODE_DECLARATION': code_declaration,
#                 'CC': [],
#                 'CONTACT': "(+257) 76 126 000",
#                 'STATUS': (
#                     reponse.declaration_statut_id.description
#                     if reponse.declaration_statut_id else None
#                 ),
#                 'PERSONNE_CONTACT_NOM': PERSONNE_CONTACT_NOM_1,
#                 'PRENOM_CLIENT': PRENOM_CLIENT_1,
#                 'PERSONNE_CONTACT': PERSONNE_CONTACT,
#                 'TYPE_DEMANDE': type_demande,
#                 'TEL_CLIENT': clientTel_1,
#                 'EMAIL_CLIENT': clientEmail_1,
#                 'DATE_OUVERTURE': DATE_OUVERTURE,
#                 'DATE_CREATION': reponse.date_creation.strftime("%d/%m/%Y %H:%M:%S"),
#                 'NUMERO_TICKET': NUMERO_TICKET,
#                 'DESCRIPTION': reponse.commentaire,
#                 'SOLUTION': reponse.commentaire,
#                 'TEMPLATE': template,
#                 'ATTACHMENT': uploaded_file,
#                 'YEAR': timezone.now().year,
#             }

#             try:
#                 send_email_auto(context)
#             except Exception as e:
#                 print(f"[ERREUR EMAIL] {code_declaration} : {e}")

#         # ✅ Retourner l'objet créé
#         return reponse
    
    
#     #==============================================================================   
#     #==============================================================================   

#     def update(self, instance, validated_data):
#         uploaded_file = validated_data.pop('docu_file', None)
#         if uploaded_file:
#             code = instance.code_declaration or generate_code_declaration(
#                 instance.declaration_type_id.pk
#             )
#             validated_data['docu_path'] = save_declaration_file(uploaded_file, code)
#         return super().update(instance, validated_data)

class I_StarlinkDeclarationSerializer(serializers.ModelSerializer):
    """Serializer pour la création/modification"""
    # Champ virtuel pour recevoir le fichier uploadé (non stocké en DB)
    docu_file = serializers.FileField(write_only=True, required=False, allow_null=True)

    # ✅ Champs virtuels pour les sites et images (many=True car FormData envoie plusieurs valeurs)
    declaration_site = serializers.ListField(
        child=serializers.IntegerField(),
        write_only=True,
        required=False,
    )
    declaration_image = serializers.ListField(
        child=serializers.ImageField(),
        write_only=True,
        required=False,
    )
    
    

    class Meta:
        model = StarlinkDeclaration
        fields = [
            'id', 'declaration_type_id', 'sujet', 'declaration_statut_id',
            'commentaire', 'user_id', 'date_creation', 'code_declaration',
            'docu_path', 'docu_file', 'kit_id', 'created_by','date_ticket',
            'declaration_site', 'declaration_image', 'en_interne',
        ]
        extra_kwargs = {
            'id': {'read_only': True},
            'date_creation': {'read_only': True},
            'code_declaration': {'read_only': True},
            'docu_path': {'read_only': True},
            'kit_id': {'required': False, 'allow_null': True},
            'en_interne': {'required': False, 'allow_null': True, 'initial': 0},
            # 'date_ticket': {'read_only': True},
        }

    def create(self, validated_data):
        uploaded_file = validated_data.pop('docu_file', None)

        # IMPORTANT: garder la valeur envoyée par le frontend pour en_interne
        validated_data.setdefault('en_interne', 0)

        # ── Génération code déclaration ───────────────────────────────────────
        type_id = validated_data.get('declaration_type_id')
        type_pk = type_id.pk if hasattr(type_id, 'pk') else type_id
        validated_data['code_declaration'] = generate_code_declaration(type_pk)

        # ── Sauvegarde fichier ────────────────────────────────────────────────
        if uploaded_file:
            attachment_data = save_declaration_file(
                uploaded_file,
                validated_data['code_declaration']
            )
            validated_data['docu_path'] = attachment_data["relative_path"]

        # ── Récupérer les données relationnelles ──────────────────────────────
        declaration_site_data = validated_data.pop('declaration_site', [])
        declaration_image_data = validated_data.pop('declaration_image', [])

        # ── Création objet en DB ──────────────────────────────────────────────
        reponse = super().create(validated_data)

        # ── Traitement des sites ──────────────────────────────────────────────
        if declaration_site_data:
            for site_id in declaration_site_data:
                try:
                    StarlinkDeclarationSites.objects.create(
                        declaration_id=reponse,
                        site_id=int(site_id)
                    )
                    print(f"✅ Site {site_id} ajouté")
                except Exception as e:
                    print(f"❌ Erreur site {site_id}: {e}")

        # ── Traitement des images ──────────────────────────────────────────────
        if declaration_image_data:
            for image_file in declaration_image_data:
                try:
                    if hasattr(image_file, 'name'):
                        StarlinkDeclarationImages.objects.create(
                            declaration_id=reponse,
                            image=image_file
                        )
                        print(f"✅ Image {image_file.name} ajoutée")
                except Exception as e:
                    print(f"❌ Erreur image: {e}")

        # ── Infos client ──────────────────────────────────────────────────────
        emailClient = reponse.kit_id.client_id if reponse.kit_id else None
        clientEmail = emailClient.email if emailClient else None
        clientTel = emailClient.telephone if emailClient else None

        PRENOM_CLIENT = emailClient.nom if emailClient else None

        PERSONNE_CONTACT = (
            emailClient.personne_contact
            if emailClient and emailClient.personne_contact
            else None
        )
        PERSONNE_CONTACT_NOM = (
            f"{PERSONNE_CONTACT} - {PRENOM_CLIENT}"
            if PERSONNE_CONTACT and PRENOM_CLIENT
            else PRENOM_CLIENT
        )

        # ── Infos User ──────────────────────────────────────────────────────
        emailClient_1 = reponse.user_id if reponse.user_id else None
        clientEmail_1 = emailClient_1.email_pro if emailClient_1 else None
        clientTel_1 = emailClient_1.telephone if emailClient_1 else None

        PRENOM_CLIENT_1 = emailClient_1.nom if emailClient_1 else None
        PERSONNE_CONTACT_1 = (
            emailClient_1.telephone
            if emailClient_1 and emailClient_1.telephone
            else None
        )

        PERSONNE_CONTACT_NOM_1 = PRENOM_CLIENT_1

        #========================================================================
        NUMERO_TICKET = f"#{reponse.id:04d}"
        code_declaration = reponse.code_declaration
        type_demande = (
            reponse.declaration_type_id.description
            if reponse.declaration_type_id else None
        )
        object_email = type_demande or f"Ticket {NUMERO_TICKET}"

        # ── Template selon qui crée ───────────────────────────────────────────
        DATE_OUVERTURE = None
        if not validated_data.get("created_by"):
            template = "starlink_declaration_reponse_resolution_ticket.html"
            DATE_OUVERTURE = reponse.date_creation.strftime("%d/%m/%Y %H:%M:%S") if reponse.date_creation else None
        else:
            template = "starlink_declaration_reponse_creation_ticket_01.html"

        # ── Envoyer l'email seulement si la déclaration n'est pas interne ──
        if getattr(reponse, 'en_interne', 0) == 0:
            tous_emails = [
                'christa@mediabox.bi',
            ]

            for email in tous_emails:
                context = {
                    'SUBJECT': object_email,
                    'EMAIL': email,
                    'SUJET_TICKET': object_email,
                    'CODE_DECLARATION': code_declaration,
                    'CC': [],
                    'CONTACT': "(+257) 76 126 000",
                    'STATUS': (
                        reponse.declaration_statut_id.description
                        if reponse.declaration_statut_id else None
                    ),
                    'PERSONNE_CONTACT_NOM': PERSONNE_CONTACT_NOM_1,
                    'PRENOM_CLIENT': PRENOM_CLIENT_1,
                    'PERSONNE_CONTACT': PERSONNE_CONTACT,
                    'TYPE_DEMANDE': type_demande,
                    'TEL_CLIENT': clientTel_1,
                    'EMAIL_CLIENT': clientEmail_1,
                    'DATE_OUVERTURE': DATE_OUVERTURE,
                    'DATE_CREATION': reponse.date_creation.strftime("%d/%m/%Y %H:%M:%S"),
                    'NUMERO_TICKET': NUMERO_TICKET,
                    'DESCRIPTION': reponse.commentaire,
                    'SOLUTION': reponse.commentaire,
                    'TEMPLATE': template,
                    'ATTACHMENT': uploaded_file,
                    'YEAR': timezone.now().year,
                }

                try:
                    send_email_auto(context)
                except Exception as e:
                    print(f"[ERREUR EMAIL] {code_declaration} : {e}")
        else:
            print(f"[INFO] Déclaration interne {reponse.id} -> email non envoyé (en_interne={reponse.en_interne})")

        # ✅ Retourner l'objet créé
        return reponse

    def update(self, instance, validated_data):
        uploaded_file = validated_data.pop('docu_file', None)
        if uploaded_file:
            code = instance.code_declaration or generate_code_declaration(
                instance.declaration_type_id.pk
            )
            validated_data['docu_path'] = save_declaration_file(uploaded_file, code)
        return super().update(instance, validated_data)