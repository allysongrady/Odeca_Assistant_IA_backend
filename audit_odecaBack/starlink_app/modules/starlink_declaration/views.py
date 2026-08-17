from rest_framework import viewsets
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django_filters.filters import BaseInFilter, NumberFilter  # Ajoutez cette ligne
from django.db.models import Q, Count
from rest_framework.filters import OrderingFilter
from django.utils.dateparse import parse_date
from rest_framework.response import Response
from .models import StarlinkDeclaration
from .serialisers import (
    J_StarlinkDeclarationSerializer,
    I_StarlinkDeclarationSerializer,
    StarlinkDeclarationListSerializer,
)
from ..starlink_client.models import StarlinkClient

class NumberInFilter(BaseInFilter, NumberFilter):
    """Filtre personnalisé pour accepter une liste de nombres"""
    pass

class StarlinkDeclarationFilter(filters.FilterSet):
    # Filtres de recherche
    sujet = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par sujet")
    commentaire = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par commentaire")
    code_declaration = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par code déclaration")
    code_declaration_exact = filters.CharFilter(field_name='code_declaration', lookup_expr='exact', help_text="Code déclaration exact")
    docu_path = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par chemin document")

    # Filtres sur kit
    kit_id = filters.NumberFilter(help_text="Filtrer par ID du kit")
    service_id = filters.NumberFilter(
        field_name='service_id',
        help_text="Filtrer par ID du service"
    )
    kit_code_client = filters.CharFilter(
        field_name='kit_id__code_client',
        lookup_expr='icontains',
        help_text="Recherche par code client du kit"
    )
    kit_site = filters.CharFilter(
        field_name='kit_id__site',
        lookup_expr='icontains',
        help_text="Recherche par site du kit"
    )
    kit_service_line = filters.CharFilter(
        field_name='kit_id__service_line',
        lookup_expr='icontains',
        help_text="Recherche par service line du kit"
    )
    
    kit_id_code_client = filters.CharFilter(
        field_name='kit_id__code_client',
        lookup_expr='icontains',
        help_text="Recherche par service line du kit"
    )
    kit_id_client_id_code_new = filters.CharFilter(
        field_name='kit_id__client_id__code_new',
        lookup_expr='icontains',
        help_text="Recherche par code new du client du kit"
    )
    kit_id_client_id_code = filters.CharFilter(
        field_name='kit_id__client_id__code',
        lookup_expr='icontains',
        help_text="Recherche par code du client du kit"
    )
    
    sens_id = filters.NumberFilter(help_text="Filtrer par ID de sens")
    canal_id = filters.NumberFilter(help_text="Filtrer par ID de canal")
    # Filtres exacts
    declaration_type_id = filters.NumberFilter(help_text="Filtrer par ID du type de déclaration")
    declaration_type_description = filters.CharFilter(
        field_name='declaration_type_id__description',
        lookup_expr='icontains',
        help_text="Recherche par description du type"
    )

    # declaration_statut_id = filters.NumberFilter(help_text="Filtrer par ID du statut")
    declaration_statut_description = filters.CharFilter(
        field_name='declaration_statut_id__description',
        lookup_expr='icontains',
        help_text="Recherche par description du statut"
    )
    
    declaration_statut_id = filters.CharFilter(
        method='filter_declaration_statut_id',
        help_text="Filtrer par ID du statut (ex: ?declaration_statut_id=1,2)"
    )
    en_interne = filters.NumberFilter(
        help_text="Filtrer par interne (0 = externe, 1 = interne)"
    )

    user_id = filters.NumberFilter(help_text="Filtrer par ID de l'utilisateur")
    created_by = filters.NumberFilter(help_text="Filtrer par ID du createur")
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
    client_id = filters.NumberFilter(
        field_name='user_id__client_id',
        help_text="Filtrer par client_id de l'utilisateur"
    )
    profil_id = filters.NumberFilter(
        field_name='user_id__profil_id',
        help_text="Filtrer par profil_id de l'utilisateur"
    )
    fonction_id = filters.NumberFilter(
        field_name='user_id__fonction_id',
        help_text="Filtrer par fonction_id de l'utilisateur"
    )
    created_by_nom = filters.CharFilter(
        field_name='created_by__nom',
        lookup_expr='icontains',
        help_text="Recherche par nom du createur"
    )
    created_by_prenom = filters.CharFilter(
        field_name='created_by__prenom',
        lookup_expr='icontains',
        help_text="Recherche par prenom du createur"
    )
    created_by_email_pro = filters.CharFilter(
        field_name='created_by__email_pro',
        lookup_expr='icontains',
        help_text="Recherche par email du createur"
    )
    created_by_telephone = filters.CharFilter(
        field_name='created_by__telephone',
        lookup_expr='icontains',
        help_text="Recherche par telephone du createur"
    )

    # Filtres de plage
    id_min = filters.NumberFilter(field_name='id', lookup_expr='gte', help_text="ID minimum")
    id_max = filters.NumberFilter(field_name='id', lookup_expr='lte', help_text="ID maximum")

    date_creation_min = filters.DateTimeFilter(field_name='date_creation', lookup_expr='gte', help_text="Date de création minimum")
    date_creation_max = filters.DateTimeFilter(field_name='date_creation', lookup_expr='lte', help_text="Date de création maximum")

    # Filtre de recherche globale
    search = filters.CharFilter(method='filter_search', help_text="Recherche globale")

    def filter_search(self, queryset, name, value):
        if value:
            query = (
                Q(sujet__icontains=value) |
                Q(commentaire__icontains=value) |
                Q(code_declaration__icontains=value) |
                Q(docu_path__icontains=value) |
                Q(kit_id__code_client__icontains=value) |
                Q(kit_id__site__icontains=value) |
                Q(kit_id__service_line__icontains=value) |
                Q(kit_id__kit_number__icontains=value) |
                Q(kit_id__device_id__icontains=value) |
                Q(kit_id__client_id__nom__icontains=value) |
                Q(kit_id__client_id__telephone__icontains=value) |
                Q(kit_id__client_id__email__icontains=value) |
                Q(kit_id__client_id__code__icontains=value) |
                Q(kit_id__client_id__code_new__icontains=value) |
                Q(kit_id__client_id__personne_contact__icontains=value) |
                Q(kit_id__client_id__nif__icontains=value) |
                Q(kit_id__client_id__adresse__icontains=value) |
                Q(declaration_type_id__description__icontains=value) |
                Q(declaration_statut_id__description__icontains=value) |
                Q(service_id__description__icontains=value) |
                Q(user_id__nom__icontains=value) |
                Q(user_id__prenom__icontains=value) |
                Q(user_id__email_pro__icontains=value) |
                Q(user_id__log_in__icontains=value) |
                Q(user_id__telephone__icontains=value) |
                Q(user_id__code_societe__icontains=value) |
                Q(user_id__client_id__nom__icontains=value) |
                Q(user_id__client_id__telephone__icontains=value) |
                Q(user_id__client_id__email__icontains=value) |
                Q(user_id__client_id__code__icontains=value) |
                Q(user_id__client_id__code_new__icontains=value) |
                Q(user_id__client_id__personne_contact__icontains=value) |
                Q(user_id__client_id__nif__icontains=value) |
                Q(user_id__client_id__adresse__icontains=value) |
                Q(created_by__nom__icontains=value) |
                Q(created_by__prenom__icontains=value) |
                Q(created_by__email_pro__icontains=value) |
                Q(created_by__log_in__icontains=value) |
                Q(created_by__telephone__icontains=value) |
                Q(created_by__code_societe__icontains=value)
            )
            if value.isdigit():
                numeric_value = int(value)
                query |= (
                    Q(id=numeric_value) |
                    Q(declaration_type_id=numeric_value) |
                    Q(declaration_statut_id=numeric_value) |
                    Q(service_id=numeric_value) |
                    Q(user_id=numeric_value) |
                    Q(created_by=numeric_value) |
                    Q(kit_id=numeric_value) |
                    Q(sens_id=numeric_value) |
                    Q(canal_id=numeric_value) |
                    Q(en_interne=numeric_value) |
                    Q(user_id__client_id=numeric_value) |
                    Q(kit_id__client_id=numeric_value)
                )
            date_value = parse_date(value)
            if date_value:
                query |= (
                    Q(date_creation__date=date_value) |
                    Q(date_ticket=date_value)
                )
            return queryset.filter(query).distinct()
        return queryset

    def filter_declaration_statut_id(self, queryset, name, value):
        if not value:
            return queryset

        statut_ids = []
        for item in str(value).split(','):
            item = item.strip()
            if not item:
                continue
            try:
                statut_ids.append(int(item))
            except ValueError:
                return queryset.none()

        if not statut_ids:
            return queryset

        return queryset.filter(declaration_statut_id_id__in=statut_ids)

    class Meta:
        model = StarlinkDeclaration
        fields = [
            'sujet', 'commentaire', 'code_declaration', 'code_declaration_exact', 'docu_path',
            'kit_id', 'service_id', 'kit_code_client', 'kit_site', 'kit_service_line',
            'declaration_type_id', 'declaration_type_description',
            'declaration_statut_id', 'declaration_statut_description',
            'en_interne',
            'user_id', 'nom', 'prenom', 'email_pro', 'log_in',
            'telephone', 'client_id','created_by',
            'profil_id', 'fonction_id',
            'created_by_nom', 'created_by_prenom',
            'created_by_email_pro', 'created_by_telephone',
            'id_min', 'id_max', 'date_creation_min', 'date_creation_max', 'search',
            'kit_id_code_client',
            'kit_id_client_id_code_new',
            'kit_id_client_id_code',
        ]

from other_modules.email_config import *
from starlink_app.modules.starlink_client_kit_abonnement.models import StarlinkClientKitAbonnement

class StarlinkDeclarationAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkDeclaration.objects.all()
    serializer_class_read = J_StarlinkDeclarationSerializer
    serializer_class_write = I_StarlinkDeclarationSerializer
    filterset_class = StarlinkDeclarationFilter
    filter_backends = [filters.DjangoFilterBackend, OrderingFilter]
    search_fields = [
        'sujet', 'commentaire', 'code_declaration', 'docu_path',
        'declaration_type_id__description',
        'declaration_statut_id__description',
        'user_id__nom',
        'user_id__prenom',
        'user_id__email_pro',
        'user_id__log_in',
        'user_id__telephone',
        'service_id__description',
        'created_by__nom',
        'created_by__prenom',
        'created_by__email_pro',
        'created_by__log_in',
        'created_by__telephone',
        'kit_id__code_client',
        'kit_id__site',
        'kit_id__service_line',
        'kit_id__kit_number',
        'kit_id__device_id',
        'kit_id__client_id__nom',
        'kit_id__client_id__telephone',
        'kit_id__client_id__email',
        'kit_id__client_id__code',
        'kit_id__client_id__code_new',
        'user_id__client_id__nom',
        'user_id__client_id__telephone',
        'user_id__client_id__email',
        'user_id__client_id__code',
        'user_id__client_id__code_new',
    ]
    ordering_fields = ['id', 'sujet', 'date_creation', 'code_declaration', 'declaration_type_id', 'declaration_statut_id', 'user_id']
    ordering = ['-date_creation']
    permit_list_expands = [
        'declaration_type_id',
        'declaration_statut_id',
        'user_id',
        'user_id__client_id', 
        'created_by',
        'kit_id',
        'service_id',
    ]


    # def perform_create(self, serializer):
    #     """
    #     Lors de la création d'une déclaration, génère automatiquement un code unique
    #     et associe l'utilisateur connecté à la déclaration
    #     """
    #     reponse = serializer.save()

    #     emailCopie = [
    #         # 'bimotiva1@gmail.com',
    #         # 'chriscedrick4@gmail.com',
    #         'jean.luc@mediabox.bi',
    #         'alexis@mediabox.bi',
    #         'christa@mediabox.bi',
    #         'martin@mediabox.bi'
    #     ]
    #     # emailCopie = ['starlink@mediabox.bi', 'alexis@mediabox.bi']
    #     NUMERO_TICKET= f"#{reponse.id:04d}" if reponse else None
    #     object_email = f"Confirmation de prise en charge de votre demande – Ticket {NUMERO_TICKET}"

    #     # Récupération du client
    #     emailClient = reponse.kit_id.client_id

    #     context = {
    #         'SUBJECT': object_email,
    #         # 'EMAIL': emailClient.email if emailClient else None,
    #         'EMAIL': "alexis@mediabox.bi",
    #         'SUJET_TICKET': object_email,
    #         'CC': emailCopie,
    #         'CONTACT': "(+257) 76 126 000",
    #         'STATUS': reponse.declaration_statut_id.description if reponse.declaration_statut_id else None,
    #         'PRENOM_CLIENT': emailClient.nom if emailClient else "Client",
    #         'DATE_CREATION': (
    #             reponse.date_creation.strftime("%d/%m/%Y %H:%M:%S")
    #             if reponse else None
    #         ),
    #         'NUMERO_TICKET':NUMERO_TICKET,
    #         'TEMPLATE': 'starlink_declaration_reponse_creation_ticket.html',
    #     }

    #     send_email_auto_with_copie(context)


    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return self.serializer_class_read
        return self.serializer_class_write

    def list(self, request, *args, **kwargs):
        import logging
        from django.db import connection
        logger = logging.getLogger(__name__)

        queryset = self.filter_queryset(self.get_queryset())

        no_pagination = request.query_params.get('no_pagination', 'false').lower() == 'true'
        if no_pagination:
            serializer = StarlinkDeclarationListSerializer(
                queryset,
                many=True,
                context=self.get_serializer_context(),
            )
            return Response(serializer.data)

        try:
            page_size = int(request.query_params.get('page_size', 5))
        except (TypeError, ValueError):
            page_size = 5

        try:
            page_number = int(request.query_params.get('page', 1))
        except (TypeError, ValueError):
            page_number = 1

        page_size = max(page_size, 1)
        page_number = max(page_number, 1)
        offset = (page_number - 1) * page_size

        _debug = {}

        count = queryset.count()
        _debug['count'] = count

        qs_sql = str(queryset.query)
        _debug['queryset_sql'] = qs_sql

        page_items = list(queryset[offset:offset + page_size])
        _debug['page_items_count'] = len(page_items)

        if len(page_items) == 0 and count > 0:
            raw_qs = list(queryset[:page_size])
            _debug['raw_qs_count'] = len(raw_qs)

            try:
                with connection.cursor() as cursor:
                    cursor.execute(qs_sql + ' LIMIT %s OFFSET %s', [page_size, offset])
                    cols = [col[0] for col in cursor.description]
                    rows = cursor.fetchall()
                    _debug['raw_sql_count'] = len(rows)
                    _debug['raw_sql_cols'] = cols[:5]
            except Exception as ex:
                _debug['raw_sql_error'] = str(ex)

            _debug['qs_clone_sql'] = str(queryset.model.objects.all().query)

        try:
            serializer = StarlinkDeclarationListSerializer(
                page_items,
                many=True,
                context=self.get_serializer_context(),
            )
            results = serializer.data
            _debug['serializer_error'] = None
        except Exception as e:
            import traceback
            tb = traceback.format_exc()
            logger.error(f"[starlink_declaration] Serialization error: {e}", exc_info=True)
            results = []
            _debug['serializer_error'] = str(e)
            _debug['serializer_traceback'] = tb

        _debug['results_count'] = len(results)
        _debug['page_size'] = page_size
        _debug['page_number'] = page_number
        _debug['offset'] = offset

        def build_page_url(target_page):
            query_params = request.query_params.copy()
            query_params['page'] = target_page
            query_params['page_size'] = page_size
            return request.build_absolute_uri(f"{request.path}?{query_params.urlencode()}")

        next_url = build_page_url(page_number + 1) if offset + page_size < count else None
        previous_url = build_page_url(page_number - 1) if page_number > 1 else None

        response_data = {
            'count': count,
            'next': next_url,
            'previous': previous_url,
            'results': results,
            '_debug': _debug,
        }
        return Response(response_data)

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.select_related(
            'declaration_type_id',
            'declaration_statut_id',
            'service_id',
            'user_id',
            'user_id__client_id',
            'created_by',
            'kit_id',
            'kit_id__client_id',
            'kit_id__type_kit',
            'kit_id__type_abonnement',
            'kit_id__gestionnaire_id',
        )




from rest_framework.decorators import api_view
from rest_framework.response import Response


from starlink_app.modules.starlink_declaration_reponse.models import StarlinkDeclarationReponse

@api_view(['GET'])
def all_document_starlink_client(request):
    #si on ne filtre pas par client, on retourne tous les documents
    client_id = request.query_params.get('client_id', None)
    data={
        "proformat":[],
        "contrat":[],
        "factures":[],
    }
    
    
    if client_id:
        #===================factures======================
        factures = StarlinkDeclaration.objects.filter(user_id__client_id=client_id,declaration_type_id=6)
        data["factures"] = [
            {
                "id": facture.id,
                "client_name": facture.user_id.client_id.nom if facture.user_id.client_id else None,
                "docu_path": facture.docu_path.url if facture.docu_path else None,
                "date_creation": facture.date_creation,
            }
            for facture in factures
        ]
        factures_reponse = StarlinkDeclarationReponse.objects.filter(client_id=client_id,declaration_id__declaration_type_id=6)
        data["factures"] = [
            {
                "id": facture_reponse.id,
                "client_name": StarlinkClient.objects.get(id=facture_reponse.client_id).nom if facture_reponse.client_id else None,
                "docu_path": facture_reponse.docu_path.url if facture_reponse.docu_path else None,
                "date_creation": facture_reponse.date_reponse,
            }
            for facture_reponse in factures_reponse
        ]
    else:
        #===================factures======================
        factures = StarlinkDeclaration.objects.filter(declaration_type_id=6)
        data["factures"] = [
            {
                "id": facture.id,
                "client_name": facture.user_id.client_id.nom if facture.user_id.client_id else None,
                "docu_path": facture.docu_path.url if facture.docu_path else None,
                "date_creation": facture.date_creation,
            }
            for facture in factures
        ]
        factures_reponse = StarlinkDeclarationReponse.objects.filter(declaration_id__declaration_type_id=6)
        data["factures"] = [
            {
                "id": facture_reponse.id,
                "client_name": StarlinkClient.objects.get(id=facture_reponse.client_id).nom if facture_reponse.client_id else None,
                "docu_path": facture_reponse.docu_path.url if facture_reponse.docu_path else None,
                "date_creation": facture_reponse.date_reponse,
            }
            for facture_reponse in factures_reponse
        ]  
        
    return Response(data)      

# Vue API corrigée
@api_view(['GET'])  # Correction: parenthèses et liste
def test_email_template(request):
    """
    Vue de test pour l'envoi d'email
    """
    try:
        # Exemple de contexte
        context = {
            'SUBJECT': 'Email de test',
            'TEMPLATE': 'email_test.html',  # Adaptez votre chemin
            'EMAIL': 'bimotiva1@gmail.com',  # Destinataire(s)
            # Optionnel: avec pièce jointe
            # 'ATTACHMENT': '/path/to/file.pdf',
            # Ou plusieurs fichiers
            # 'ATTACHMENT': ['file1.pdf', 'file2.pdf'],
            # Variables supplémentaires pour le template
            'user_name': 'Utilisateur Test',
            'message': 'Ceci est un email de test'
        }
        
        success, result = send_email_auto(context)
        
        if success:
            return Response({
                'status': 'success',
                'message': f'Email envoyé avec succès',
                'result': result
            })
        else:
            return Response({
                'status': 'error',
                'message': f'Erreur lors de l\'envoi : {result}'
            }, status=500)
            
    except Exception as e:
        return Response({
            'status': 'error',
            'message': f'Erreur inattendue : {str(e)}'
        }, status=500)
        
 
#  @api_view(['POST'])   
#  def insert_declaration_tickets(request):
#      """
#      avant dinser on recuperer le statut dans la tb starlink_declaration, (c la id de la tabl et le statut, on ajoute dans la tb starlink_declaration_historique, puis on retourne dans la tb starlink_declaration, on met a jour la colonne statut)
     
#      a chak fois quon chance le statut on envois un email saut pour le statut 7
     
#      NB: on peut uploader de document, si on les envois on inser dans  starlink_declaration_images
     
#      insertion dans declaration_historique, puis on change le statut (
#         dans la tb declaration je change le statut a 2 
#      )
#      """

from rest_framework.decorators import api_view, parser_classes
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from rest_framework.response import Response
from rest_framework import status
from django.utils import timezone
from django.shortcuts import get_object_or_404

from .models import StarlinkDeclaration
from ..starlink_declaration_historique.models import StarlinkDeclarationHistorique
from ..starlink_declaration_images.models import StarlinkDeclarationImages
from ..starlink_declaration_statut.models import StarlinkDeclarationStatut
from gestionUtilisateur.modules.admin_user.models import admin_user_new
from other_modules.email_config import *

# ID du statut qui déclenche l'envoi d'email (Réassigné, selon votre code précédent)
STATUT_ID_EMAIL_TRIGGER = 7


# @api_view(['POST'])
# @parser_classes([MultiPartParser, FormParser, JSONParser])
# def insert_declaration_tickets(request):
#     """
#     Workflow de traitement d'un ticket (déclaration) :

#     1. Récupère la déclaration concernée (declaration_id).
#     2. Insère une entrée dans starlink_declaration_historique
#        (statut_id, user_id, commentaire, date_insertion auto).
#     3. Met à jour le statut de la déclaration dans starlink_declaration
#        (declaration_statut_id), ainsi que date_cloture (si clôture) et
#        service_id (si réassignation).
#     4. Si des fichiers sont envoyés, les insère dans starlink_declaration_images.
#     5. Envoie un email uniquement si le nouveau statut == 7 (Réassigné).

#     Payload attendu (multipart/form-data OU JSON) :
#         declaration_id      (int, requis)
#         statut_id           (int, requis)          -> nouveau statut
#         user_id             (int, requis)          -> qui traite
#         commentaire         (str, optionnel/obligatoire selon statut)
#         date_cloture        (str ISO, optionnel)    -> si clôture
#         service_id          (int, optionnel)        -> si réassignation
#         image               (file, optionnel, multiple: image_0, image_1... 
#                               ou plusieurs champs 'image' dans FormData)
#     """

#     data = request.data

#     # ── 1. Validation des champs obligatoires ──────────────────────────────
#     declaration_id = data.get('declaration_id')
#     statut_id = data.get('statut_id')
#     user_id = data.get('user_id')

#     if not declaration_id:
#         return Response(
#             {"error": "declaration_id est requis"},
#             status=status.HTTP_400_BAD_REQUEST
#         )
#     if not statut_id:
#         return Response(
#             {"error": "statut_id est requis"},
#             status=status.HTTP_400_BAD_REQUEST
#         )

#     # ── 2. Récupération de la déclaration ───────────────────────────────────
#     declaration = get_object_or_404(StarlinkDeclaration, pk=declaration_id)

#     # ── 3. Récupération du statut (validation qu'il existe) ────────────────
#     statut = get_object_or_404(StarlinkDeclarationStatut, pk=statut_id)

#     # ── 4. Récupération de l'utilisateur (optionnel mais recommandé) ───────
#     user_instance = None
#     if user_id:
#         try:
#             user_instance = admin_user_new.objects.get(pk=user_id)
#         except admin_user_new.DoesNotExist:
#             user_instance = None

#     commentaire = data.get('commentaire')

#     # ── 5. Insertion dans l'historique ──────────────────────────────────────
#     try:
#         historique = StarlinkDeclarationHistorique.objects.create(
#             declaration_id=declaration,
#             statut_id=statut,
#             user_id=user_instance,
#             commentaire=commentaire,
#         )
#         print(f"✅ Historique créé : {historique.id}")
#     except Exception as e:
#         return Response(
#             {"error": f"Erreur lors de la création de l'historique : {e}"},
#             status=status.HTTP_500_INTERNAL_SERVER_ERROR
#         )

#     # ── 6. Mise à jour du statut de la déclaration ──────────────────────────
#     declaration.declaration_statut_id = statut

#     date_cloture = data.get('date_cloture')
#     if date_cloture:
#         declaration.date_cloture = date_cloture

#     service_id = data.get('service_id')
#     if service_id:
#         try:
#             declaration.service_id_id = int(service_id)
#         except (TypeError, ValueError):
#             pass

#     declaration.save()
#     print(f"✅ Déclaration {declaration.id} mise à jour -> statut {statut_id}")

#     # ── 7. Traitement des fichiers joints (optionnel) ──────────────────────
#     uploaded_images = request.FILES.getlist('image')
#     images_created = []
#     if uploaded_images:
#         for image_file in uploaded_images:
#             try:
#                 img = StarlinkDeclarationImages.objects.create(
#                     declaration_id=declaration,
#                     image=image_file,
#                 )
#                 images_created.append(img.id)
#                 print(f"✅ Image {image_file.name} ajoutée")
#             except Exception as e:
#                 print(f"❌ Erreur image {image_file.name}: {e}")

#     # ── 8. Envoi d'email uniquement si statut == 7 (Réassigné) ─────────────
#     email_sent = False
#     if int(statut_id) == STATUT_ID_EMAIL_TRIGGER:
#         try:
#             emailClient = declaration.user_id
#             clientEmail = emailClient.email_pro if emailClient else None
#             clientNom = emailClient.nom if emailClient else None

#             NUMERO_TICKET = f"#{declaration.id:04d}"
#             code_declaration = declaration.code_declaration
#             type_demande = (
#                 declaration.declaration_type_id.description
#                 if declaration.declaration_type_id else None
#             )
#             object_email = type_demande or f"Ticket {NUMERO_TICKET}"

#             tous_emails = [
#                 'christa@mediabox.bi',
#             ]

#             for email in tous_emails:
#                 context = {
#                     'SUBJECT': f"Réassignation - {object_email}",
#                     'EMAIL': email,
#                     'SUJET_TICKET': object_email,
#                     'CODE_DECLARATION': code_declaration,
#                     'CC': [],
#                     'CONTACT': "(+257) 76 126 000",
#                     'STATUS': statut.description,
#                     'PRENOM_CLIENT': clientNom,
#                     'TYPE_DEMANDE': type_demande,
#                     'EMAIL_CLIENT': clientEmail,
#                     'DATE_CREATION': declaration.date_creation.strftime("%d/%m/%Y %H:%M:%S"),
#                     'NUMERO_TICKET': NUMERO_TICKET,
#                     'DESCRIPTION': declaration.commentaire,
#                     'SOLUTION': commentaire,
#                     'TEMPLATE': "starlink_declaration_reponse_reassignation_ticket.html",
#                     'YEAR': timezone.now().year,
#                 }
#                 try:
#                     send_email_auto(context)
#                     email_sent = True
#                 except Exception as e:
#                     print(f"[ERREUR EMAIL] {code_declaration} : {e}")
#         except Exception as e:
#             print(f"[ERREUR PREPARATION EMAIL] {e}")

#     # ── 9. Réponse ────────────────────────────────────────────────────────
#     return Response(
#         {
#             "success": True,
#             "declaration_id": declaration.id,
#             "nouveau_statut": statut.description,
#             "historique_id": historique.id,
#             "images_ajoutees": images_created,
#             "email_envoye": email_sent,
#         },
#         status=status.HTTP_200_OK
#     )
