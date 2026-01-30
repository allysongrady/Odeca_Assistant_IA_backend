from rest_framework import viewsets
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django.db.models import Q
from .models import StarlinkClient
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.hashers import make_password
from django.db import connection
from rest_framework.views import APIView
from gestionUtilisateur.modules.admin_user.models import admin_user_new
from .serialisers import J_StarlinkClientSerializer, I_StarlinkClientSerializer, StarlinkClientReadSerializer

class StarlinkClientFilter(filters.FilterSet):
    # Filtres de recherche
    nom = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par nom (insensible à la casse)")
    email = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par email (insensible à la casse)")
    telephone = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par téléphone (insensible à la casse)")
    code = filters.CharFilter(field_name='code_new', lookup_expr='icontains', help_text="Recherche par code (utilise code_new)")
    personne_contact = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par personne de contact")
    nif = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par NIF")
    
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
            'id_min', 'id_max', 'search'
        ]

class StarlinkClientAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkClient.objects.all()
    serializer_class_read = StarlinkClientReadSerializer  # Utilise le serializer qui inclut code_new
    serializer_class_write = I_StarlinkClientSerializer   # Utilise le serializer sans code_new pour création
    filterset_class = StarlinkClientFilter
    search_fields = [
        'nom', 'email', 'telephone', 'code_new', 'personne_contact', 'nif',
        'type_client__description', 'nature_client_id__description'
    ]
    ordering_fields = ['id', 'nom', 'email', 'telephone', 'code_new', 'type_client', 'nature_client_id']
    ordering = ['id']
    permit_list_expands = [
        'type_client',
        'nature_client_id',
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
        queryset = super().get_queryset()
        return queryset.select_related('type_client', 'nature_client_id').order_by('id')
    
    def perform_create(self, serializer):
        """
        Actions à effectuer lors de la création
        Le code_new sera généré automatiquement par le trigger PostgreSQL
        """
        instance = serializer.save()
        # Recharger l'instance pour récupérer le code_new généré par le trigger
        instance.refresh_from_db()
        return instance
    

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
                client_id=item.id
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