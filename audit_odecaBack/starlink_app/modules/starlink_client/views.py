from rest_framework import viewsets
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django.db.models import Q, Count
from .models import StarlinkClient
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.hashers import make_password
from django.db import connection
from rest_framework.views import APIView
from gestionUtilisateur.modules.admin_user.models import admin_user_new
from .serialisers import J_StarlinkClientSerializer, I_StarlinkClientSerializer, StarlinkClientReadSerializer
from ..starlink_client_kit_abonnement.models import StarlinkClientKitAbonnement
from ..starlink_type_kit.serialisers import StarlinkTypeKitSerializer
from ..starlink_type_abonnement.serialisers import StarlinkTypeAbonnementSerializer

class StarlinkClientFilter(filters.FilterSet):
    # Filtres de recherche
    nom = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par nom (insensible à la casse)")
    email = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par email (insensible à la casse)")
    telephone = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par téléphone (insensible à la casse)")
    code = filters.CharFilter(field_name='code_new', lookup_expr='icontains', help_text="Recherche par code (utilise code_new)")
    personne_contact = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par personne de contact")
    nif = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par NIF")
    is_active = filters.BooleanFilter(field_name='is_active', help_text="Filtrer par statut actif/inactif")
     # --- nouveaux filtres ---
    province_id = filters.NumberFilter(help_text="Filtrer par ID de province")
    commune_id = filters.NumberFilter(help_text="Filtrer par ID de commune")
    zone_id = filters.NumberFilter(help_text="Filtrer par ID de zone")
    colline_id = filters.NumberFilter(help_text="Filtrer par ID de colline")
    sens_id = filters.NumberFilter(help_text="Filtrer par ID de sens")
    canal_id = filters.NumberFilter(help_text="Filtrer par ID de canal")
    
    utilisateur_date_creation_gte = filters.DateFilter(
        method='filter_utilisateur_date_creation_gte'
    )

    utilisateur_date_creation_lte = filters.DateFilter(
        method='filter_utilisateur_date_creation_lte'
    )

    def filter_utilisateur_date_creation_gte(self, queryset, name, value):
        client_ids = admin_user_new.objects.filter(
            date_create__date__gte=value
        ).values_list('client_id_id', flat=True)

        return queryset.filter(id__in=client_ids)

    def filter_utilisateur_date_creation_lte(self, queryset, name, value):
        client_ids = admin_user_new.objects.filter(
            date_create__date__lte=value
        ).values_list('client_id_id', flat=True)

        return queryset.filter(id__in=client_ids)
        
    # Filtres exacts
    type_client = filters.NumberFilter(help_text="Filtrer par ID du type de client")
    type_client_description = filters.CharFilter(
        field_name='type_client__description', 
        lookup_expr='icontains',
        help_text="Recherche par description du type de client"
    )
    
    nature_client_id = filters.NumberFilter(help_text="Filtrer par ID de la nature du client")
    nature_client_description = filters.CharFilter(
        field_name='nature_client_id__description',
        lookup_expr='icontains',
        help_text="Recherche par description de la nature du client"
    )
    
    # Filtres de plage
    id_min = filters.NumberFilter(field_name='id', lookup_expr='gte', help_text="ID minimum")
    id_max = filters.NumberFilter(field_name='id', lookup_expr='lte', help_text="ID maximum")
    
    # Filtre de recherche globale
    search = filters.CharFilter(method='filter_search', help_text="Recherche globale dans nom, email, téléphone, codes")
    
    def filter_search(self, queryset, name, value):
        """Recherche globale dans plusieurs champs"""
        if value:
            return queryset.filter(
                Q(nom__icontains=value) |
                Q(email__icontains=value) |
                Q(telephone__icontains=value) |
                Q(code_new__icontains=value) |  # Recherche dans code_new au lieu de code
                Q(personne_contact__icontains=value) |
                Q(nif__icontains=value) |
                Q(type_client__description__icontains=value) |
                Q(nature_client_id__description__icontains=value)
            )
        return queryset
    
    class Meta:
        model = StarlinkClient
        fields = [
            'nom', 'email', 'telephone', 'code', 'personne_contact', 'nif',
            'type_client', 'type_client_description', 'nature_client_id', 'nature_client_description',
            'id_min', 'id_max', 'search','utilisateur_date_creation_gte',
            'utilisateur_date_creation_lte',
            'province_id', 'commune_id', 'zone_id', 'colline_id', 'sens_id', 'canal_id'
        ]

from django.db import transaction
from rest_framework import serializers

# class StarlinkClientAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
#     queryset = StarlinkClient.objects.all()
#     serializer_class_read = StarlinkClientReadSerializer  # Utilise le serializer qui inclut code_new
#     serializer_class_write = I_StarlinkClientSerializer   # Utilise le serializer sans code_new pour création
#     filterset_class = StarlinkClientFilter
#     search_fields = [
#         'nom', 'email', 'telephone', 'code_new', 'personne_contact', 'nif',
#         'type_client__description', 'nature_client_id__description'
#     ]
#     ordering_fields = ['id', 'nom', 'email', 'telephone', 'code_new', 'type_client', 'nature_client_id', 'nombre_abo']
#     # ordering = ['id']
#     permit_list_expands = [
#         'type_client',
#         'nature_client_id',
#         'referral_source_id',
#     ]
    
#     def get_serializer_class(self):
#         """
#         Retourne le serializer approprié selon l'action
#         """
#         if self.action in ['list', 'retrieve']:
#             return StarlinkClientReadSerializer  # Inclut code_new dans les réponses GET
#         elif self.action in ['create', 'update', 'partial_update']:
#             return I_StarlinkClientSerializer    # Exclut code_new des payloads POST/PUT/PATCH
#         return super().get_serializer_class()
    
    

#     def get_queryset(self):
#         return StarlinkClient.objects.select_related(
#             'type_client',
#             'nature_client_id'
#         ).annotate(
#             nombre_abo=Count('abonnements__service_line', distinct=True)
#         ).order_by('-nombre_abo')
    
#     def perform_create(self, serializer):
#         """
#         Actions à effectuer lors de la création
#         Le code_new sera généré automatiquement par le trigger PostgreSQL
#         """
#         with transaction.atomic():
#             #nif doit etre unique, on verifie si le nif existe deja
            
#             instance = serializer.save()
#             create_users_from_clients_call(instance)  # Crée l'utilisateur associé au client
#             # Recharger l'instance pour récupérer le code_new généré par le trigger
#             instance.refresh_from_db()
#             return instance
 
class StarlinkClientAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkClient.objects.all()
    serializer_class_read = StarlinkClientReadSerializer  # Utilise le serializer qui inclut code_new
    serializer_class_write = I_StarlinkClientSerializer   # Utilise le serializer sans code_new pour création
    filterset_class = StarlinkClientFilter
    search_fields = [
        'nom', 'email', 'telephone', 'code_new', 'personne_contact', 'nif',
        'type_client__description', 'nature_client_id__description'
    ]
    ordering_fields = ['id', 'nom', 'email', 'telephone', 'code_new', 'type_client', 'nature_client_id', 'nombre_abo']
    # ordering = ['id']
    permit_list_expands = [
        'type_client',
        'nature_client_id',
        'referral_source_id',
        'province_id',
        'commune_id',
        'commune_id.PROVINCE_ID',
        'zone_id',
        'zone_id.COMMUNE_ID',
        'zone_id.COMMUNE_ID.PROVINCE_ID',
        'colline_id',
        'colline_id.ZONE_ID',
        'colline_id.ZONE_ID.COMMUNE_ID',
        'colline_id.ZONE_ID.COMMUNE_ID.PROVINCE_ID',
    ]

    def get_serializer_class(self):
        """
        Retourne le serializer approprié selon l'action
        """
        if self.action in ['list', 'retrieve']:
            return StarlinkClientReadSerializer  # Inclut code_new dans les réponses GET
        elif self.action in ['create', 'update', 'partial_update']:
            return I_StarlinkClientSerializer    # Exclut code_new des payloads POST/PUT/PATCH
        return super().get_serializer_class()

    def get_queryset(self):
        return StarlinkClient.objects.select_related(
            'type_client',
            'nature_client_id'
        ).annotate(
            nombre_abo=Count('abonnements__service_line', distinct=True)
        ).order_by('-nombre_abo')

    def _get_creer_par(self):
        """
        Récupère l'admin_user à associer au champ 'creer_par'.

        ⚠️ À ADAPTER : la relation exacte entre request.user (utilisateur authentifié)
        et admin_user_new dépend de votre système d'authentification.
        Décommentez / adaptez l'une des options ci-dessous.
        """
        user = getattr(self.request, 'user', None)

        if not user or not getattr(user, 'is_authenticated', False):
            return None

        # OPTION A : request.user EST déjà une instance de admin_user_new
        if isinstance(user, admin_user_new):
            return user

        # OPTION B : request.user est un User Django lié à admin_user_new via un FK "user"
        # return admin_user_new.objects.filter(user=user).first()

        # OPTION C : le lien se fait par email
        # return admin_user_new.objects.filter(email_pro=user.email).first()

        return None

    def perform_create(self, serializer):
        """
        Actions à effectuer lors de la création.
        Le code_new sera généré automatiquement par le trigger PostgreSQL.
        Le téléphone (si 'non_communique') est généré après le save(),
        une fois l'ID de l'instance connu.
        """
        with transaction.atomic():
            instance = serializer.save(creer_par=self._get_creer_par())

            # Génère le téléphone à partir de l'ID une fois l'instance créée
            if instance.telephone_non_communique == 1 or not instance.telephone:
                instance.telephone = f"+257{str(instance.id).zfill(8)}"
                instance.save(update_fields=['telephone'])

            create_users_from_clients_call(instance)  # Crée l'utilisateur associé au client

            # Recharger l'instance pour récupérer le code_new généré par le trigger
            instance.refresh_from_db()
            return instance

    def perform_update(self, serializer):
        """
        Mise à jour : nif et telephone sont neutralisés côté serializer (validate()),
        donc ils resteront inchangés quel que soit le contenu du payload.
        """
        with transaction.atomic():
            instance = serializer.save()
            instance.refresh_from_db()
            return instance
 
 
def create_users_from_clients_call(data):
    # Import tardif

    user_exists = admin_user_new.objects.filter(
        log_in=data.email
    ).exists() or admin_user_new.objects.filter(
        email_pro=data.email
    ).exists()

    if not user_exists:
        user = admin_user_new.objects.create(
            nom=data.nom,
            prenom=None,
            log_in=data.email,
            email_pro=data.email,
            telephone=data.telephone,
            password=make_password("12345"),
            profil_id_id=15,
            fonction_id_id=14,
            code_societe='UID22010016',
            color='#0F056B',
            client_id_id=data.id
        )
        return user
    return None  

@api_view(['GET'])
def create_users_from_clients(request):
    get_all_client = StarlinkClient.objects.all()
    created_users = []

    for item in get_all_client:
        email = item.email

        # Vérifier si l'utilisateur existe déjà
        user_exists = admin_user_new.objects.filter(
            log_in=email
        ).exists() or admin_user_new.objects.filter(
            email_pro=email
        ).exists()

        if not user_exists:
            user = admin_user_new.objects.create(
                nom=item.nom,
                prenom=None,
                log_in=email,
                email_pro=email,
                telephone=item.telephone,
                password=make_password("12345"),  # mot de passe hashé
                profil_id_id=15,
                fonction_id_id=14,
                code_societe='UID22010016',
                color='#0F056B',
                client_id_id=item.id
            )
            created_users.append(user.log_in)

    return Response(
        {
            "message": "Traitement terminé",
            # "users_created": created_users,
            "total_created": len(created_users)
        },
        status=status.HTTP_201_CREATED
    )



# ===================================================================================
# ===================================================================================
# views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Q

from .models import StarlinkClient
from ..starlink_declaration.models import StarlinkDeclaration
from ..starlink_recouvrement.models import StarlinkRecouvrement
from ..starlink_client_kit_abonnement.models import StarlinkClientKitAbonnement


class StarlinkClientRechercheView(APIView):
    """
    GET /api/starlink/clients/trombinoscope/?q=<nom_ou_code>

    Recherche un ou plusieurs clients par nom (LIKE) ou code,
    et renvoie toutes les infos liées : abonnements/kits (sites),
    déclarations et recouvrements.
    """

    def get(self, request):
        q = request.query_params.get('q', '').strip()

        if not q:
            return Response(
                {"detail": "Le paramètre 'q' (nom ou code) est requis."},
                status=status.HTTP_400_BAD_REQUEST
            )

        clients = StarlinkClient.objects.filter(
            Q(nom__icontains=q) |
            Q(code_new__icontains=q)
        ).distinct()

        if not clients.exists():
            return Response(
                {"detail": "Aucun client trouvé."},
                status=status.HTTP_404_NOT_FOUND
            )

        resultats = []

        for client in clients:
            abonnements = StarlinkClientKitAbonnement.objects.filter(
                client_id=client.id
            ).select_related('type_kit', 'type_abonnement', 'gestionnaire_id')

            declarations = StarlinkDeclaration.objects.filter(
                kit_id__client_id=client.id
            ).select_related(
                'declaration_type_id',
                'declaration_statut_id',
                'service_id',
                'kit_id'
            )

            recouvrements = StarlinkRecouvrement.objects.filter(
                client_id=client.id
            ).select_related('type_recouvrement_id')

            resultats.append({
                "client": {
                    "id": client.id,
                    "nom": client.nom,
                    "code": client.code,
                    "code_new": client.code_new,
                    "telephone": client.telephone,
                    "email": client.email,
                    "adresse": client.adresse,
                    "is_active": client.is_active,
                },
                "abonnements": [
                    {
                        "id": a.id,
                        "code_client": a.code_client,
                        "site": a.site,
                        "service_line": a.service_line,
                        "type_kit": str(a.type_kit) if a.type_kit else None,
                        "type_abonnement": str(a.type_abonnement) if a.type_abonnement else None,
                        "gestionnaire": str(a.gestionnaire_id) if a.gestionnaire_id else None,
                        "kit_number": a.kit_number,
                        "device_id": a.device_id,
                        "statut": a.statut,
                        "date_insertion": a.date_insertion,
                    }
                    for a in abonnements
                ],
                "declarations": [
                    {
                        "id": d.id,
                        "code_declaration": d.code_declaration,
                        "sujet": d.sujet,
                        "statut": str(d.declaration_statut_id) if d.declaration_statut_id else None,
                        "type": str(d.declaration_type_id) if d.declaration_type_id else None,
                        "service": str(d.service_id) if d.service_id else None,
                        "date_creation": d.date_creation,
                        "date_ticket": d.date_ticket,
                        "commentaire": d.commentaire,
                        "kit": {
                            "id": d.kit_id.id,
                            "code_client": d.kit_id.code_client,
                            "site": d.kit_id.site,
                            "kit_number": d.kit_id.kit_number,
                        } if d.kit_id else None,
                    }
                    for d in declarations
                ],
                "recouvrements": [
                    {
                        "id": r.id,
                        "code": r.code,
                        "nom": r.nom,
                        "mois": r.mois,
                        "periode": r.periode,
                        "type_recouvrement": str(r.type_recouvrement_id) if r.type_recouvrement_id else None,
                        "montant_du": r.montant_du,
                        "montant_paye": r.montant_paye,
                        "date_paiement": r.date_paiement,
                        "montant_rembourse": r.montant_rembourse,
                        "date_remboursement": r.date_remboursement,
                    }
                    for r in recouvrements
                ],
            })

        return Response(resultats, status=status.HTTP_200_OK)
# ===================================================================================
# ===================================================================================




class StarlinkAbonnementsStatAPIView(APIView):
    def get(self, request):
        query = """
        WITH total_abonnements AS (
            SELECT COUNT(*) AS nb_total_abonnement_a_payer
            FROM starlink.starlink_client_kit_abonnement
        ),
        paiements_par_echeance AS (
            SELECT
                ap.echeance_id,
                COUNT(*) FILTER (WHERE ap.statut_validation_paiement_id = 1) AS nb_valide,
                COUNT(*) FILTER (WHERE ap.statut_validation_paiement_id = 2) AS nb_en_attente_validation,
                COUNT(*) FILTER (WHERE ap.statut_validation_paiement_id = 3) AS nb_refuse
            FROM starlink.starlink_abonnement_paiement ap
            GROUP BY ap.echeance_id
        )
        SELECT
            e.id AS echeance_id,
            e.description AS echeance,
            t.nb_total_abonnement_a_payer,
            COALESCE(p.nb_valide, 0) AS nb_valide,
            COALESCE(p.nb_en_attente_validation, 0) AS nb_en_attente_validation,
            COALESCE(p.nb_refuse, 0) AS nb_refuse,
            (
                t.nb_total_abonnement_a_payer
                - COALESCE(p.nb_valide, 0)
                - COALESCE(p.nb_en_attente_validation, 0)
                - COALESCE(p.nb_refuse, 0)
            ) AS nb_non_traite
        FROM starlink.starlink_echeance e
        CROSS JOIN total_abonnements t
        LEFT JOIN paiements_par_echeance p
            ON p.echeance_id = e.id
        ORDER BY e.id;
        """

        with connection.cursor() as cursor:
            cursor.execute(query)
            columns = [col[0] for col in cursor.description]
            results = [dict(zip(columns, row)) for row in cursor.fetchall()]

        return Response(results)


class StarlinkDashClientKitAPIView(APIView):
    def get(self, request):
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM starlink.starlink_dash_client_kit")
            columns = [col[0] for col in cursor.description]
            results = [
                dict(zip(columns, row)) for row in cursor.fetchall()
            ]
        return Response(results)


class StarlinkClientDetailsAPIView(APIView):
    """
    Endpoint pour retourner les détails complets d'un client avec ses kits, abonnements et service lines
    GET /starlink/client-details/{client_id}/
    GET /starlink/client-details/?client_id={client_id}
    """
    
    def get(self, request, client_id=None):
        # Support pour les deux formats: /client-details/115/ et /client-details/?client_id=115
        if client_id is None:
            client_id = request.query_params.get('client_id')
        
        if not client_id:
            return Response(
                {'error': 'Le paramètre client_id est requis'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            # Récupérer le client
            client = StarlinkClient.objects.select_related(
                'type_client', 
                'nature_client_id'
            ).get(id=client_id)
            
            # Récupérer tous les kits/abonnements du client
            kits_abonnements = StarlinkClientKitAbonnement.objects.filter(
                client_id=client_id
            ).select_related(
                'type_kit',
                'type_abonnement',
                'gestionnaire_id',
                'gestionnaire_id__user_id'
            )
            
            # Construire la réponse
            client_data = {
                'id': client.id,
                'nom': client.nom,
                'code': client.code_new if client.code_new else client.code,
                'telephone': client.telephone,
                'email': client.email,
                'personne_contact': client.personne_contact,
                'nif': client.nif,
                'adresse': client.adresse,
                'type_client': {
                    'id': client.type_client.id,
                    'description': client.type_client.description,
                } if client.type_client else None,
                'nature_client': {
                    'id': client.nature_client_id.id,
                    'description': client.nature_client_id.description,
                } if client.nature_client_id else None,
                # --- nouveaux champs ---
                'province_id': client.province_id,
                'commune_id': client.commune_id,
                'zone_id': client.zone_id,
                'colline_id': client.colline_id,
                'sens_id': client.sens_id,
                'canal_id': client.canal_id,
                'telephone_non_communique': client.telephone_non_communique,
                'email_non_communique': client.email_non_communique,
                'nif_non_communique': client.nif_non_communique,
                'reference_nom': client.reference_nom,
                'reference_email': client.reference_email,
                'reference_telephone': client.reference_telephone,
                'kits_abonnements': []

            }
            
            # Ajouter les kits et abonnements
            for ka in kits_abonnements:
                gestionnaire_data = None
                if ka.gestionnaire_id:
                    gestionnaire_data = {
                        'id': ka.gestionnaire_id.id,
                        'description': ka.gestionnaire_id.description,
                        'user': None
                    }
                    if ka.gestionnaire_id.user_id:
                        gestionnaire_data['user'] = {
                            'id': ka.gestionnaire_id.user_id.admin_id,
                            'nom': ka.gestionnaire_id.user_id.nom,
                            'prenom': ka.gestionnaire_id.user_id.prenom,
                            'email': ka.gestionnaire_id.user_id.email_pro,
                            'telephone': ka.gestionnaire_id.user_id.telephone,
                        }
                
                client_data['kits_abonnements'].append({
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
            
            return Response(client_data, status=status.HTTP_200_OK)
            
        except StarlinkClient.DoesNotExist:
            return Response(
                {'error': f'Client avec ID {client_id} non trouvé'},
                status=status.HTTP_404_NOT_FOUND
            )
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )