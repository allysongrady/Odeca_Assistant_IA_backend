from rest_framework import viewsets
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django_filters.filters import BaseInFilter, NumberFilter  # Ajoutez cette ligne
from django.db.models import Q, Count
from .models import StarlinkDeclaration
from .serialisers import J_StarlinkDeclarationSerializer, I_StarlinkDeclarationSerializer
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
        field_name='kit_id__service_id',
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
    
    declaration_statut_id = NumberInFilter(
        field_name='declaration_statut_id',
        help_text="Filtrer par ID du statut (ex: ?declaration_statut_id=1,2)"
    )
    en_interne = filters.NumberFilter(
        help_text="Filtrer par interne (0 = externe, 1 = interne)"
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

    # Filtres de plage
    id_min = filters.NumberFilter(field_name='id', lookup_expr='gte', help_text="ID minimum")
    id_max = filters.NumberFilter(field_name='id', lookup_expr='lte', help_text="ID maximum")

    date_creation_min = filters.DateTimeFilter(field_name='date_creation', lookup_expr='gte', help_text="Date de création minimum")
    date_creation_max = filters.DateTimeFilter(field_name='date_creation', lookup_expr='lte', help_text="Date de création maximum")

    # Filtre de recherche globale
    search = filters.CharFilter(method='filter_search', help_text="Recherche globale")

    def filter_search(self, queryset, name, value):
        if value:
            return queryset.filter(
                Q(sujet__icontains=value) |
                Q(commentaire__icontains=value) |
                Q(code_declaration__icontains=value) |
                Q(docu_path__icontains=value) |
                Q(kit_id__code_client__icontains=value) |
                Q(kit_id__site__icontains=value) |
                Q(kit_id__service_line__icontains=value) |
                Q(declaration_type_id__description__icontains=value) |
                Q(declaration_statut_id__description__icontains=value) |
                Q(user_id__nom__icontains=value) |
                Q(user_id__prenom__icontains=value) |
                Q(user_id__email_pro__icontains=value) |
                Q(user_id__log_in__icontains=value) |
                Q(user_id__telephone__icontains=value)
            )
        return queryset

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
    search_fields = [
        'sujet', 'commentaire', 'code_declaration', 'docu_path',
        'declaration_type_id__description',
        'declaration_statut_id__description',
        'user_id__nom',
        'user_id__prenom',
        'user_id__email_pro',
        'user_id__log_in',
        'user_id__telephone',
        'service_id__description'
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

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.select_related('declaration_type_id', 'declaration_statut_id', 'user_id', 'kit_id')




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
#      avant dinser on recuperer le statut dans la tb declaration, (c la id de la tabl et le statut, on ajoute dans la tb historique, puis on retourne dans la tb declaration, on met a jour la colonne statut)
     
#      a chak fois quon chance le statut on envois un email saut pour le statut 7
     
#      NB: on peut uploader de document, si on les envois on inser dans s. declaration image
     
#      insertion dans declaration_historique, puis on change le statut (
#         dans la tb declaration je change le statut a 2 
#      )
#      """
    