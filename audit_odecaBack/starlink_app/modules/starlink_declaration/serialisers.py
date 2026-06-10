from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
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

class J_StarlinkDeclarationSerializer(FlexFieldsModelSerializer):
    """Serializer pour la lecture avec relations"""
    declaration_type_id = J_StarlinkDeclarationTypeSerializer(read_only=True)
    declaration_statut_id = J_StarlinkDeclarationStatutSerializer(read_only=True)
    user_id = AdminUserSimpleSerializer(read_only=True)
    kit_id = KitWithClientSerializer(read_only=True)
    nombre_reponses = serializers.SerializerMethodField()

    class Meta:
        model = StarlinkDeclaration
        fields = '__all__'
        expandable_fields = {
            'declaration_type_id': J_StarlinkDeclarationTypeSerializer,
            'declaration_statut_id': J_StarlinkDeclarationStatutSerializer,
            'user_id': AdminUserSimpleSerializer,
            'created_by': AdminUserSimpleSerializer,
            'kit_id': KitWithClientSerializer,
        }

    def get_nombre_reponses(self, obj):
        return obj.reponses.count()

from django.utils import timezone

class I_StarlinkDeclarationSerializer(serializers.ModelSerializer):
    """Serializer pour la création/modification"""
    # Champ virtuel pour recevoir le fichier uploadé (non stocké en DB)
    docu_file = serializers.FileField(write_only=True, required=False, allow_null=True)

    class Meta:
        model = StarlinkDeclaration
        fields = [
            'id', 'declaration_type_id', 'sujet', 'declaration_statut_id',
            'commentaire', 'user_id', 'date_creation', 'code_declaration',
            'docu_path', 'docu_file', 'kit_id','created_by'
        ]
        extra_kwargs = {
            'id': {'read_only': True},
            'date_creation': {'read_only': True},
            'code_declaration': {'read_only': True},  # généré automatiquement
            'docu_path': {'read_only': True},          # rempli automatiquement via docu_file
            'kit_id': {'required': False, 'allow_null': True},
        }

    # def create(self, validated_data):

    #     uploaded_file = validated_data.pop('docu_file', None)

    #     type_id = validated_data.get('declaration_type_id')
    #     type_pk = type_id.pk if hasattr(type_id, 'pk') else type_id

    #     validated_data['code_declaration'] = generate_code_declaration(type_pk)

    #     attachment_data = None

    #     # ✅ Gestion fichier
    #     if uploaded_file:

    #         attachment_data = save_declaration_file(
    #             uploaded_file,
    #             validated_data['code_declaration']
    #         )

    #         # ✅ Enregistrer chemin relatif en DB
    #         validated_data['docu_path'] = attachment_data["relative_path"]

    #     # ✅ Création objet
    #     reponse = super().create(validated_data)

    #     NUMERO_TICKET = f"#{reponse.id:04d}"

    #     type_demande = (
    #         reponse.declaration_type_id.description
    #         if reponse.declaration_type_id
    #         else None
    #     )
    #     object_email = type_demande or f"Ticket {NUMERO_TICKET}"

        

    #     emailClient = reponse.kit_id.client_id if reponse.kit_id else None
    #     clientEmail = emailClient.email if emailClient else None
    #     clientTel = emailClient.telephone if emailClient else None
    #     code_declaration=reponse.code_declaration if reponse.code_declaration else None
        
    #     emailCopie = [
    #         clientEmail,
    #         'alexis@mediabox.bi',
    #         'starlink_client_support@mediabox.bi',
    #         'christa@mediabox.bi',
    #     ]
    #     # emailCopie = [
    #     #     'chriscedrick4@gmail.com',
    #     #     'alexis@mediabox.bi',
    #     #     # 'jeanluckashindi812@gmail.com',
    #     # ]
    #     template = None

    #     PRENOM_CLIENT = (
    #         emailClient.nom
    #         if emailClient
    #         else None
    #     )

    #     PERSONNE_CONTACT = (
    #         emailClient.personne_contact
    #         if emailClient and emailClient.personne_contact
    #         else None
    #     )

    #     PERSONNE_CONTACT_NOM = (
    #         f"{PERSONNE_CONTACT} - {PRENOM_CLIENT}"
    #         if PERSONNE_CONTACT and PRENOM_CLIENT
    #         else PRENOM_CLIENT
    #     )
        

            
                

    #     TYPE_DEMANDE = type_demande
    #     statut_desc=False

    #     if not validated_data.get("user_id"):
    #         # client 
    #         # template = "starlink_declaration_reponse_creation_ticket.html"
    #         template = "starlink_declaration_reponse_creation_ticket_01.html"
            
            
       
    #     else:
    #         # mediabox
    #         template = "starlink_declaration_reponse_resolution_ticket.html"
            
            
   
        

    #     # ✅ Envoi emails
    #     for itemEmail in emailCopie:

    #         context = {
    #             'SUBJECT': object_email,
    #             'EMAIL': itemEmail,
    #             # 'EMAIL': "chriscedrick4@gmail.com",
    #             'SUJET_TICKET': object_email,
    #             'CODE_DECLARATION': code_declaration,
    #             'CC': emailCopie,
    #             'CONTACT': "(+257) 76 126 000",
    #             'STATUS': (
    #                 reponse.declaration_statut_id.description
    #                 if reponse.declaration_statut_id
    #                 else None
    #             ),
    #             'PERSONNE_CONTACT_NOM': PERSONNE_CONTACT_NOM,
    #             'PRENOM_CLIENT': PRENOM_CLIENT,
    #             'PERSONNE_CONTACT': PERSONNE_CONTACT,
    #             'TYPE_DEMANDE': TYPE_DEMANDE,
    #             'TEL_CLIENT': clientTel,
    #             'EMAIL_CLIENT': clientEmail,
    #             'DATE_CREATION': (
    #                 reponse.date_creation.strftime("%d/%m/%Y %H:%M:%S")
    #             ),
    #             'NUMERO_TICKET': NUMERO_TICKET,
    #             'DESCRIPTION': reponse.commentaire,
    #             'TEMPLATE': template,

    #             # ✅ chemin absolu pour pièce jointe email
    #             'ATTACHMENT': uploaded_file
    #         }

    #         try:
    #             send_email_auto(context)

    #         except Exception as e:
    #             print("Erreur envoi email :", e)

    #     return reponse
    
    #==============================================================================   
    def create(self, validated_data):
        uploaded_file = validated_data.pop('docu_file', None)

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

        # ── Création objet en DB ──────────────────────────────────────────────
        reponse = super().create(validated_data)

        # ── Infos client ──────────────────────────────────────────────────────
        emailClient = reponse.kit_id.client_id if reponse.kit_id else None
        clientEmail = emailClient.email        if emailClient else None
        clientTel   = emailClient.telephone    if emailClient else None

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
        clientEmail_1 = emailClient_1.email_pro        if emailClient_1 else None
        clientTel_1   = emailClient_1.telephone    if emailClient_1 else None
        
        PRENOM_CLIENT_1 = emailClient_1.nom if emailClient_1 else None
        PERSONNE_CONTACT_1 = (
            emailClient_1.telephone
            if emailClient_1 and emailClient_1.telephone
            else None
        )
        
        PERSONNE_CONTACT_NOM_1 = (
            f"{PERSONNE_CONTACT_1} - {PRENOM_CLIENT_1}"
            if PERSONNE_CONTACT_1 and PRENOM_CLIENT_1
            else PRENOM_CLIENT_1
        )
#========================================================================
        NUMERO_TICKET    = f"#{reponse.id:04d}"
        code_declaration = reponse.code_declaration
        type_demande     = (
            reponse.declaration_type_id.description
            if reponse.declaration_type_id else None
        )
        object_email = type_demande or f"Ticket {NUMERO_TICKET}"

        # ── Template selon qui crée ───────────────────────────────────────────
        # user_id absent = côté client, présent = côté Mediabox
        if not validated_data.get("user_id"):
            template = "starlink_declaration_reponse_creation_ticket_01.html"
        else:
            template = "starlink_declaration_reponse_resolution_ticket.html"

        # ── Destinataires (filtrer les None) ──────────────────────────────────
        tous_emails = [
            # clientEmail,
            # 'alexis@mediabox.bi',
            # 'starlink_client_support@mediabox.bi',
            'christa@mediabox.bi',
            # 'bimotiva1@mediabox.bi',
        ] 

      
        for email in tous_emails:
        # ── Contexte email ────────────────────────────────────────────────────
        # send_email_auto supporte les Django File objects directement
        # donc on passe uploaded_file tel quel (pas besoin du chemin absolu)
            context = {
                'SUBJECT':              object_email,
                'EMAIL':                email,        # send_email_auto gère les listes
                'SUJET_TICKET':         object_email,
                'CODE_DECLARATION':     code_declaration,
                'CC':                   [],                 # déjà tous dans EMAIL
                'CONTACT':              "(+257) 76 126 000",
                'STATUS': (
                    reponse.declaration_statut_id.description
                    if reponse.declaration_statut_id else None
                ),
                'PERSONNE_CONTACT_NOM': PERSONNE_CONTACT_NOM_1,
                'PRENOM_CLIENT':        PRENOM_CLIENT_1,
                'PERSONNE_CONTACT':     PERSONNE_CONTACT,
                'TYPE_DEMANDE':         type_demande,
                'TEL_CLIENT':           clientTel_1,
                'EMAIL_CLIENT':         clientEmail_1,
                'DATE_CREATION':        reponse.date_creation.strftime("%d/%m/%Y %H:%M:%S"),
                'NUMERO_TICKET':        NUMERO_TICKET,
                'DESCRIPTION':          reponse.commentaire,
                'SOLUTION':             reponse.commentaire,
                'TEMPLATE':             template,
                'ATTACHMENT':           uploaded_file,      # Django File — supporté par send_email_auto
                'YEAR':                 timezone.now().year,
            }
            
       

            try:
                send_email_auto(context)
            except Exception as e:
                print(f"[ERREUR EMAIL] {code_declaration} : {e}")

        return reponse
    #==============================================================================   
    #==============================================================================   

    def update(self, instance, validated_data):
        uploaded_file = validated_data.pop('docu_file', None)
        if uploaded_file:
            code = instance.code_declaration or generate_code_declaration(
                instance.declaration_type_id.pk
            )
            validated_data['docu_path'] = save_declaration_file(uploaded_file, code)
        return super().update(instance, validated_data)
