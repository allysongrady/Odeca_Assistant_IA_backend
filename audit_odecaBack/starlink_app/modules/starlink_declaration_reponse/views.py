from uuid import uuid4

from rest_framework import viewsets
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django.db.models import Q
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from .models import StarlinkDeclarationReponse
from .serialisers import J_StarlinkDeclarationReponseSerializer, I_StarlinkDeclarationReponseSerializer
from ..starlink_declaration.models import StarlinkDeclaration
from ..starlink_declaration.serialisers import J_StarlinkDeclarationSerializer
from ..starlink_client.models import StarlinkClient
from ..starlink_client.serialisers import J_StarlinkClientSerializer
from gestionUtilisateur.modules.admin_user.models import admin_user_new
from ..starlink_declaration.serialisers import AdminUserSimpleSerializer

from ..starlink_declaration_statut.models import StarlinkDeclarationStatut

class StarlinkDeclarationReponseFilter(filters.FilterSet):
    statut = filters.NumberFilter(field_name='statut', help_text="Filtrer par statut (0=non lu, 1=lu...)")

    # Filtres de recherche
    reponse = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par réponse")
    docu_path = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par chemin document")
    
    # Filtres exacts
    declaration_id = filters.NumberFilter(help_text="Filtrer par ID de la déclaration")
    declaration_sujet = filters.CharFilter(
        field_name='declaration_id__sujet',
        lookup_expr='icontains',
        help_text="Recherche par sujet de la déclaration"
    )
    
    declaration_statut_id = filters.NumberFilter(help_text="Filtrer par ID du statut")
    declaration_statut_description = filters.CharFilter(
        field_name='declaration_statut_id__description',
        lookup_expr='icontains',
        help_text="Recherche par description du statut"
    )
    
    user_id = filters.NumberFilter(help_text="Filtrer par ID de l'utilisateur")
    nom = filters.CharFilter(
        field_name='user_id__nom',
        lookup_expr='icontains',
        help_text="Recherche par nom de l'utilisateur"
    )
    prenom = filters.CharFilter(
        field_name='user_id__prenom',
        lookup_expr='icontains',
        help_text="Recherche par prénom de l'utilisateur"
    )
    email_pro = filters.CharFilter(
        field_name='user_id__email_pro',
        lookup_expr='icontains',
        help_text="Recherche par email de l'utilisateur"
    )
    log_in = filters.CharFilter(
        field_name='user_id__log_in',
        lookup_expr='icontains',
        help_text="Recherche par login de l'utilisateur"
    )
    telephone = filters.CharFilter(
        field_name='user_id__telephone',
        lookup_expr='icontains',
        help_text="Recherche par téléphone de l'utilisateur"
    )
    code_societe = filters.CharFilter(
        field_name='user_id__code_societe',
        lookup_expr='icontains',
        help_text="Recherche par code société de l'utilisateur"
    )
    client_id = filters.NumberFilter(
        field_name='user_id__client_id',
        help_text="Filtrer par client_id de l'utilisateur"
    )
    client_id_direct = filters.NumberFilter(
        field_name='client_id',
        help_text="Filtrer par client_id direct de la réponse"
    )
    profil_id = filters.NumberFilter(
        field_name='user_id__profil_id',
        help_text="Filtrer par profil_id de l'utilisateur"
    )
    fonction_id = filters.NumberFilter(
        field_name='user_id__fonction_id',
        help_text="Filtrer par fonction_id de l'utilisateur"
    )
    
    # Filtres de plage
    id_min = filters.NumberFilter(field_name='id', lookup_expr='gte', help_text="ID minimum")
    id_max = filters.NumberFilter(field_name='id', lookup_expr='lte', help_text="ID maximum")
    
    date_reponse_min = filters.DateTimeFilter(field_name='date_reponse', lookup_expr='gte', help_text="Date de réponse minimum")
    date_reponse_max = filters.DateTimeFilter(field_name='date_reponse', lookup_expr='lte', help_text="Date de réponse maximum")
    
    # Filtre de recherche globale
    search = filters.CharFilter(method='filter_search', help_text="Recherche globale")
    
    def filter_search(self, queryset, name, value):
        if value:
            return queryset.filter(
                Q(reponse__icontains=value) |
                Q(docu_path__icontains=value) |
                Q(declaration_id__sujet__icontains=value) |
                Q(declaration_id__commentaire__icontains=value) |
                Q(declaration_statut_id__description__icontains=value) |
                Q(user_id__nom__icontains=value) |
                Q(user_id__prenom__icontains=value) |
                Q(user_id__email_pro__icontains=value) |
                Q(user_id__log_in__icontains=value) |
                Q(user_id__telephone__icontains=value) |
                Q(user_id__code_societe__icontains=value)
            )
        return queryset
    
    class Meta:
        model = StarlinkDeclarationReponse
        fields = [
            'statut', 'reponse', 'docu_path', 'declaration_id', 'declaration_sujet',
            'declaration_statut_id', 'declaration_statut_description',
            'user_id', 'nom', 'prenom', 'email_pro', 'log_in',
            'telephone', 'code_societe', 'client_id', 'client_id_direct',
            'profil_id', 'fonction_id',
            'id_min', 'id_max', 'date_reponse_min', 'date_reponse_max', 'search'
        ]

# from other_modules.email_config import *
# from django.utils import timezone
# class StarlinkDeclarationReponseAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
#     queryset = StarlinkDeclarationReponse.objects.all()
#     serializer_class_read = J_StarlinkDeclarationReponseSerializer
#     serializer_class_write = I_StarlinkDeclarationReponseSerializer
#     filterset_class = StarlinkDeclarationReponseFilter
#     search_fields = [
#         'reponse', 'docu_path',
#         'declaration_id__sujet',
#         'declaration_id__commentaire',
#         'declaration_statut_id__description',
#         'user_id__nom',
#         'user_id__prenom',
#         'user_id__email_pro',
#         'user_id__log_in',
#         'user_id__telephone',
#         'user_id__code_societe'
#     ]
#     ordering_fields = ['id', 'date_reponse', 'declaration_id', 'declaration_statut_id', 'user_id']
#     ordering = ['-date_reponse', '-id']  # Ordre décroissant: les plus récentes en premier
#     permit_list_expands = [
#         'declaration_id',
#         'declaration_id.declaration_type_id',
#         'declaration_id.declaration_statut_id',
#         'declaration_id.user_id',
#         'declaration_id.created_by',
#         'declaration_statut_id',
#         'user_id',
#     ]
    
#     def get_serializer_class(self):
#         if self.action in ['list', 'retrieve']:
#             return self.serializer_class_read
#         return self.serializer_class_write
    
#     def get_queryset(self):
#         if getattr(self, 'action', None) == 'groupees_par_declaration':
#             queryset = self.queryset.all()
#         else:
#             queryset = super().get_queryset()
#         return queryset.select_related(
#             'declaration_id',
#             'declaration_id__declaration_type_id',
#             'declaration_id__declaration_statut_id',
#             'declaration_id__user_id',
#             'declaration_id__created_by',
#             'declaration_statut_id',
#             'user_id'
#         )
    
      
#     def perform_create(self, serializer):
#         """
#         Lors de la création d'une réponse, met à jour automatiquement
#         le statut de la déclaration avec le statut de la réponse
#         """
#         reponse = serializer.save()

#         # =========================
#         # PIECE JOINTE
#         # =========================
#         attachment_path = None

#         if reponse.docu_path:
#             attachment_path = os.path.join(
#                 settings.MEDIA_ROOT,
#                 reponse.docu_path.lstrip('/')
#             )

#         emailCopie = [
#             # 'bimotiva1@gmail.com',
#             # 'chriscedrick4@gmail.com',
#             # 'jean.luc@mediabox.bi',
#             'alexis@mediabox.bi',
#             'starlink_client_support@mediabox.bi',
#             # 'martin@mediabox.bi',
#         ]

#         # Numéro ticket formaté
#         NUMERO_TICKET = (
#             f"#{reponse.declaration_id.id:04d}"
#             if reponse.declaration_id else None
#         )

#         object_email = (
#             f"Confirmation de résolution de votre demande – "
#             f"Ticket {NUMERO_TICKET}"
#         )

#         # Vérification client
#         emailClient = None
#         if reponse.client_id:
#             emailClient = StarlinkClient.objects.filter(
#                 id=reponse.client_id
#             ).first()

#         context = {
#             'SUBJECT': object_email,
#             'EMAIL': emailClient,
#             'SUJET_TICKET': object_email,
#             'CC': emailCopie,
#             'STATUS': reponse.declaration_statut_id.description if reponse.declaration_statut_id else None,
#             'CONTACT': "(+257) 76 126 000",
#             'PRENOM_CLIENT': emailClient.nom if emailClient else "Client",
#             'DATE_OUVERTURE': (
#                 reponse.declaration_id.date_creation.strftime("%d/%m/%Y %H:%M:%S")
#                 if reponse.declaration_id else None
#             ),
#             'DATE_CLOTURE': (
#                 reponse.date_reponse.strftime("%d/%m/%Y %H:%M:%S")
#                 if reponse.date_reponse else None
#             ),
#             'SOLUTION': reponse.reponse if reponse.reponse else None,
#             'NUMERO_TICKET': f"{NUMERO_TICKET}" if NUMERO_TICKET else None,
#             'TEMPLATE': 'starlink_declaration_reponse_resolution_ticket.html',
#             'YEAR': timezone.now().year,

#             # ✅ chemin absolu pour pièce jointe email
#             'ATTACHMENT': attachment_path
#         }

#         send_email_auto_with_copie(context)

#         # Mise à jour statut déclaration
#         if reponse.declaration_statut_id and reponse.declaration_id:
#             declaration = reponse.declaration_id
#             declaration.declaration_statut_id = reponse.declaration_statut_id
#             declaration.save(update_fields=['declaration_statut_id'])

#         return reponse
        
#     def perform_update(self, serializer):
#         """
#         Lors de la mise à jour d'une réponse, met à jour automatiquement 
#         le statut de la déclaration si le statut de la réponse change
#         """
#         reponse = serializer.save()
        
#         # Mettre à jour le statut de la déclaration
#         if reponse.declaration_statut_id:
#             declaration = reponse.declaration_id
#             declaration.declaration_statut_id = reponse.declaration_statut_id
#             declaration.save(update_fields=['declaration_statut_id'])
        
#         return reponse

#     @action(detail=False, methods=['get'], url_path='groupees-par-declaration')
#     def groupees_par_declaration(self, request):
#         # Récupérer toutes les déclarations qui ont des réponses
#         declarations = StarlinkDeclaration.objects.filter(
#             reponses__isnull=False
#         ).distinct().select_related(
#             'declaration_type_id',
#             'declaration_statut_id',
#             'user_id',
#             'created_by',
#             'kit_id',
#             'kit_id__client_id',
#             'kit_id__type_kit',
#             'kit_id__type_abonnement',
#             'kit_id__gestionnaire_id',
#         ).prefetch_related('reponses__user_id', 'reponses__declaration_statut_id')
        
#         # Appliquer les filtres si nécessaires
#         declaration_id = request.query_params.get('declaration_id')
#         client_id = request.query_params.get('client_id')
#         user_id = request.query_params.get('user_id')
#         reponse_client_id = request.query_params.get('reponse_client_id')

#         if declaration_id:
#             declarations = declarations.filter(id=declaration_id)
#         if client_id:
#             declarations = declarations.filter(user_id__client_id=client_id)
#         if user_id:
#             declarations = declarations.filter(user_id__admin_id=user_id)
#         if reponse_client_id:
#             declarations = declarations.filter(reponses__client_id=reponse_client_id).distinct()
        
#         # Construire la réponse personnalisée
#         results = []
#         for declaration in declarations:
#             # Sérialiser la déclaration
#             declaration_data = J_StarlinkDeclarationSerializer(
#                 declaration,
#                 expand=['created_by']
#             ).data
            
#             # Récupérer toutes les réponses pour cette déclaration
#             reponses = StarlinkDeclarationReponse.objects.filter(
#                 declaration_id=declaration.id
#             ).select_related(
#                 'user_id',
#                 'declaration_statut_id'
#             ).order_by('-date_reponse')

#             # Pré-charger les admin_users référencés par client_id
#             client_ids = [r.client_id for r in reponses if r.client_id is not None]
#             clients_map = {
#                 u.admin_id: AdminUserSimpleSerializer(u).data
#                 for u in admin_user_new.objects.filter(admin_id__in=client_ids)
#             } if client_ids else {}

#             # Sérialiser les réponses
#             reponses_data = []
#             for reponse in reponses:
#                 reponse_data = {
#                     'id': reponse.id,
#                     'reponse': reponse.reponse,
#                     'date_reponse': reponse.date_reponse,
#                     'docu_path': reponse.docu_path,
#                     'statut': reponse.statut,
#                     'client_id': clients_map.get(reponse.client_id) if reponse.client_id else None,
#                     'declaration_statut_id': {
#                         'id': reponse.declaration_statut_id.id,
#                         'description': reponse.declaration_statut_id.description
#                     } if reponse.declaration_statut_id else None,
#                     'user_id': {
#                         'admin_id': reponse.user_id.admin_id,
#                         'nom': reponse.user_id.nom,
#                         'prenom': reponse.user_id.prenom,
#                         'log_in': reponse.user_id.log_in,
#                         'email_pro': reponse.user_id.email_pro,
#                         'telephone': reponse.user_id.telephone,
#                         'photo': reponse.user_id.photo.url if reponse.user_id.photo else None,
#                         'profil_id': reponse.user_id.profil_id_id,
#                         'fonction_id': reponse.user_id.fonction_id_id,
#                         'is_active': reponse.user_id.is_active,
#                         'code_societe': reponse.user_id.code_societe,
#                         'is_superuser': reponse.user_id.is_superuser,
#                         'date_create': reponse.user_id.date_create,
#                         'color': reponse.user_id.color,
#                         'client_id': reponse.user_id.client_id
#                     } if reponse.user_id else None
#                 }
#                 reponses_data.append(reponse_data)
            
#             # Construire l'objet final
#             result = {
#                 'declaration': declaration_data,
#                 'reponses': reponses_data,
#                 'nombre_reponses': len(reponses_data),
#                 'nombre_reponses_non_lues': sum(1 for r in reponses_data if r.get('statut') == 0 or r.get('statut') is None),
#             }
#             results.append(result)
        
#         return Response({
#             'count': len(results),
#             'results': results
#         }, status=status.HTTP_200_OK)



from other_modules.email_config import *
from django.utils import timezone

class StarlinkDeclarationReponseAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkDeclarationReponse.objects.all()
    serializer_class_read = J_StarlinkDeclarationReponseSerializer
    serializer_class_write = I_StarlinkDeclarationReponseSerializer
    filterset_class = StarlinkDeclarationReponseFilter
    search_fields = [
        'reponse', 'docu_path',
        'declaration_id__sujet',
        'declaration_id__commentaire',
        'declaration_statut_id__description',
        'user_id__nom',
        'user_id__prenom',
        'user_id__email_pro',
        'user_id__log_in',
        'user_id__telephone',
        'user_id__code_societe'
    ]
    ordering_fields = ['id', 'date_reponse', 'declaration_id', 'declaration_statut_id', 'user_id']
    ordering = ['-date_reponse', '-id']
    permit_list_expands = [
        'declaration_id',
        'declaration_id.declaration_type_id',
        'declaration_id.declaration_statut_id',
        'declaration_id.user_id',
        'declaration_id.created_by',
        'declaration_statut_id',
        'user_id',
    ]

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return self.serializer_class_read
        return self.serializer_class_write

    def get_queryset(self):
        if getattr(self, 'action', None) == 'groupees_par_declaration':
            queryset = self.queryset.all()
        else:
            queryset = super().get_queryset()
        return queryset.select_related(
            'declaration_id',
            'declaration_id__declaration_type_id',
            'declaration_id__declaration_statut_id',
            'declaration_id__user_id',
            'declaration_id__created_by',
            'declaration_statut_id',
            'user_id'
        )

    # ============================================================
    # LOGIQUE MÉTIER PARTAGÉE
    # ============================================================

    # def _handle_post_save(self, reponse, send_email=False):
    #     # Mise à jour statut déclaration
    #     if reponse.declaration_statut_id and reponse.declaration_id:
    #         declaration = reponse.declaration_id
    #         declaration.declaration_statut_id = reponse.declaration_statut_id
    #         declaration.save(update_fields=['declaration_statut_id'])
            
    #     #-------------------------------------------------------------------------- 
        
    #     emailClient = None
    #     if reponse.declaration_id:
    #         emailClient = reponse.declaration_id.kit_id.client_id
            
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
        
     
        
    #     clientTel = emailClient.telephone if emailClient else None
    #     clientEmail = emailClient.email if emailClient else None
        

    #     TYPE_DEMANDE = (
    #         reponse.declaration_id.declaration_type_id.description
    #         if reponse.declaration_id.declaration_type_id
    #         else None
    #     )
    #     code_declaration=reponse.declaration_id.code_declaration if reponse.declaration_id else None
        

    #     if not reponse.user_id:
    #         template = "starlink_declaration_reponse_resolution_ticket.html"
    #         object_email = (
    #             f"Confirmation de résolution de votre demande – "
    #             f"Ticket {code_declaration}"
    #         )
    #     else:
    #         template = "starlink_declaration_reponse_creation_ticket_01.html" 
    #         object_email=  TYPE_DEMANDE
    #     #--------------------------------------------------------------------------    

    #     # Email uniquement à la création
    #     if send_email:
    #         attachment_path = None
    #         if reponse.docu_path:
    #             attachment_path = os.path.join(
    #                 settings.MEDIA_ROOT,
    #                 reponse.docu_path.lstrip('/')
    #             )

    #         emailCopie = [
    #             'alexis@mediabox.bi',
    #             # 'starlink_client_support@mediabox.bi',
    #         ]

    #         NUMERO_TICKET = (
    #             f"#{reponse.declaration_id.id:04d}"
    #             if reponse.declaration_id else None
    #         )


           

    #         context = {
    #             'SUBJECT':        object_email,
    #             'EMAIL':          'chriscedrick4@gmail.com',
    #             # 'EMAIL':          emailClient,
    #             'SUJET_TICKET':   object_email,
    #             'CC':             emailCopie,
    #             'STATUS':         reponse.declaration_statut_id.description if reponse.declaration_statut_id else None,
    #             'CONTACT':        "(+257) 76 126 000",
    #             'PRENOM_CLIENT':  emailClient.nom if emailClient else None,
    #             'DATE_OUVERTURE': (
    #                 reponse.declaration_id.date_creation.strftime("%d/%m/%Y %H:%M:%S")
    #                 if reponse.declaration_id else None
    #             ),
    #             'DATE_CREATION': (
    #                 reponse.declaration_id.date_creation.strftime("%d/%m/%Y %H:%M:%S")
    #                 if reponse.declaration_id else None
    #             ),
    #             "TEL_CLIENT":clientTel,
    #             'EMAIL_CLIENT': clientEmail,
    #             "CODE_DECLARATION":code_declaration,
    #             "PERSONNE_CONTACT_NOM":PERSONNE_CONTACT_NOM,
    #             "TYPE_DEMANDE":TYPE_DEMANDE,
    #             'DESCRIPTION': reponse.declaration_id.commentaire if reponse.declaration_id else None,
    #             'DATE_CLOTURE':   (
    #                 reponse.date_reponse.strftime("%d/%m/%Y %H:%M:%S")
    #                 if reponse.date_reponse else None
    #             ),
    #             'SOLUTION':       reponse.reponse or None,
    #             'NUMERO_TICKET':  NUMERO_TICKET,
    #             'TEMPLATE':       template,
    #             'YEAR':           timezone.now().year,
    #             'ATTACHMENT':     attachment_path,
    #         }

    #         send_email_auto_with_copie(context)

    def _handle_post_save(self, reponse, send_email=False):
    # Mise à jour statut déclaration
        if reponse.declaration_statut_id and reponse.declaration_id:
            declaration = reponse.declaration_id
            declaration.declaration_statut_id = reponse.declaration_statut_id
            declaration.save(update_fields=['declaration_statut_id'])

        # --------------------------------------------------------------------------
        # FIX : sécuriser toute la chaîne declaration_id → kit_id → client_id
        emailClient = None
        if reponse.declaration_id and reponse.declaration_id.kit_id:
            emailClient = reponse.declaration_id.kit_id.client_id  # peut encore être None si client_id est nullable

        template = None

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
        
        status_description = None
        if reponse.statut:
            try:
                statut_obj = StarlinkDeclarationStatut.objects.filter(id=int(reponse.statut)).first()
                status_description = statut_obj.description if statut_obj else None
            except (ValueError, TypeError):
                status_description = None

        

        clientTel   = emailClient.telephone if emailClient else None
        clientEmail = emailClient.email     if emailClient else None

        TYPE_DEMANDE = (
            reponse.declaration_id.declaration_type_id.description
            if reponse.declaration_id and reponse.declaration_id.declaration_type_id
            else None
        )

        code_declaration = (
            reponse.declaration_id.code_declaration
            if reponse.declaration_id else None
        )

        if not reponse.user_id:
            template     = "starlink_declaration_reponse_resolution_ticket.html"
            object_email = TYPE_DEMANDE
        else:
            template     = "starlink_declaration_reponse_creation_ticket_01.html"
            object_email = f"Confirmation de résolution de votre demande – Ticket {TYPE_DEMANDE}"

        # --------------------------------------------------------------------------
        if send_email:
            attachment_path = None
            if reponse.docu_path:
                attachment_path = os.path.join(
                    settings.MEDIA_ROOT,
                    reponse.docu_path.lstrip('/')
                )

            emailCopie = ['alexis@mediabox.bi','starlink_client_support@mediabox.bi', 'christa@mediabox.bi']

            NUMERO_TICKET = (
                f"#{reponse.declaration_id.id:04d}"
                if reponse.declaration_id else None
            )

            context = {
                'SUBJECT':               object_email,
                'EMAIL':                 clientEmail,
                'SUJET_TICKET':          object_email,
                'CC':                    emailCopie,
                'STATUS':                status_description,
                'CONTACT':               "(+257) 76 126 000",
                'PRENOM_CLIENT':         PRENOM_CLIENT,
                'DATE_OUVERTURE':        reponse.declaration_id.date_creation.strftime("%d/%m/%Y %H:%M:%S") if reponse.declaration_id else None,
                'DATE_CREATION':         reponse.declaration_id.date_creation.strftime("%d/%m/%Y %H:%M:%S") if reponse.declaration_id else None,
                'TEL_CLIENT':            clientTel,
                'EMAIL_CLIENT':          clientEmail,
                'CODE_DECLARATION':      code_declaration,
                'PERSONNE_CONTACT_NOM':  PERSONNE_CONTACT_NOM,
                'TYPE_DEMANDE':          TYPE_DEMANDE,
                'SOLUTION':           reponse.declaration_id.commentaire if reponse.declaration_id else None,
                'DATE_CLOTURE':          reponse.date_reponse.strftime("%d/%m/%Y %H:%M:%S") if reponse.date_reponse else None,
                'DESCRIPTION':              reponse.reponse or None,
                'NUMERO_TICKET':         NUMERO_TICKET,
                'TEMPLATE':              template,
                'YEAR':                  timezone.now().year,
                'ATTACHMENT':            attachment_path,
            }

            send_email_auto_with_copie(context)

    def perform_create(self, serializer):
        serializer['statut'] = 2
        reponse = serializer.save()
        self._handle_post_save(reponse, send_email=True)

    def perform_update(self, serializer):
        reponse = serializer.save()
        self._handle_post_save(reponse, send_email=False)

    # ============================================================
    # ACTION GROUPÉES PAR DÉCLARATION
    # ============================================================

    @action(detail=False, methods=['get'], url_path='groupees-par-declaration')
    def groupees_par_declaration(self, request):
        declarations = StarlinkDeclaration.objects.filter(
            reponses__isnull=False
        ).distinct().select_related(
            'declaration_type_id',
            'declaration_statut_id',
            'user_id',
            'created_by',
            'kit_id',
            'kit_id__client_id',
            'kit_id__type_kit',
            'kit_id__type_abonnement',
            'kit_id__gestionnaire_id',
        ).prefetch_related('reponses__user_id', 'reponses__declaration_statut_id')

        declaration_id    = request.query_params.get('declaration_id')
        client_id         = request.query_params.get('client_id')
        user_id           = request.query_params.get('user_id')
        reponse_client_id = request.query_params.get('reponse_client_id')

        if declaration_id:
            declarations = declarations.filter(id=declaration_id)
        if client_id:
            declarations = declarations.filter(user_id__client_id=client_id)
        if user_id:
            declarations = declarations.filter(user_id__admin_id=user_id)
        if reponse_client_id:
            declarations = declarations.filter(reponses__client_id=reponse_client_id).distinct()

        results = []
        for declaration in declarations:
            declaration_data = J_StarlinkDeclarationSerializer(
                declaration,
                expand=['created_by']
            ).data

            reponses = StarlinkDeclarationReponse.objects.filter(
                declaration_id=declaration.id
            ).select_related(
                'user_id',
                'declaration_statut_id'
            ).order_by('-date_reponse')

            client_ids = [r.client_id for r in reponses if r.client_id is not None]
            clients_map = {
                u.admin_id: AdminUserSimpleSerializer(u).data
                for u in admin_user_new.objects.filter(admin_id__in=client_ids)
            } if client_ids else {}

            reponses_data = []
            for reponse in reponses:
                reponse_data = {
                    'id':                    reponse.id,
                    'reponse':               reponse.reponse,
                    'date_reponse':          reponse.date_reponse,
                    'docu_path':             reponse.docu_path,
                    'statut':                reponse.statut,
                    'client_id':             clients_map.get(reponse.client_id) if reponse.client_id else None,
                    'declaration_statut_id': {
                        'id':          reponse.declaration_statut_id.id,
                        'description': reponse.declaration_statut_id.description
                    } if reponse.declaration_statut_id else None,
                    'user_id': {
                        'admin_id':    reponse.user_id.admin_id,
                        'nom':         reponse.user_id.nom,
                        'prenom':      reponse.user_id.prenom,
                        'log_in':      reponse.user_id.log_in,
                        'email_pro':   reponse.user_id.email_pro,
                        'telephone':   reponse.user_id.telephone,
                        'photo':       reponse.user_id.photo.url if reponse.user_id.photo else None,
                        'profil_id':   reponse.user_id.profil_id_id,
                        'fonction_id': reponse.user_id.fonction_id_id,
                        'is_active':   reponse.user_id.is_active,
                        'code_societe':reponse.user_id.code_societe,
                        'is_superuser':reponse.user_id.is_superuser,
                        'date_create': reponse.user_id.date_create,
                        'color':       reponse.user_id.color,
                        'client_id':   reponse.user_id.client_id
                    } if reponse.user_id else None
                }
                reponses_data.append(reponse_data)

            results.append({
                'declaration':               declaration_data,
                'reponses':                  reponses_data,
                'nombre_reponses':           len(reponses_data),
                'nombre_reponses_non_lues':  sum(1 for r in reponses_data if r.get('statut') == 0 or r.get('statut') is None),
            })

        return Response({
            'count':   len(results),
            'results': results
        }, status=status.HTTP_200_OK)