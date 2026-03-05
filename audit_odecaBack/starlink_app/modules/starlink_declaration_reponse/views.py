from rest_framework import viewsets
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django.db.models import Q
from .models import StarlinkDeclarationReponse
from .serialisers import J_StarlinkDeclarationReponseSerializer, I_StarlinkDeclarationReponseSerializer

class StarlinkDeclarationReponseFilter(filters.FilterSet):
    # Filtres de recherche
    reponse = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par réponse")
    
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
    user_nom = filters.CharFilter(
        field_name='user_id__nom',
        lookup_expr='icontains',
        help_text="Recherche par nom de l'utilisateur"
    )
    user_prenom = filters.CharFilter(
        field_name='user_id__prenom',
        lookup_expr='icontains',
        help_text="Recherche par prénom de l'utilisateur"
    )
    user_email = filters.CharFilter(
        field_name='user_id__email_pro',
        lookup_expr='icontains',
        help_text="Recherche par email de l'utilisateur"
    )
    user_login = filters.CharFilter(
        field_name='user_id__log_in',
        lookup_expr='icontains',
        help_text="Recherche par login de l'utilisateur"
    )
    user_telephone = filters.CharFilter(
        field_name='user_id__telephone',
        lookup_expr='icontains',
        help_text="Recherche par téléphone de l'utilisateur"
    )
    user_code_societe = filters.CharFilter(
        field_name='user_id__code_societe',
        lookup_expr='icontains',
        help_text="Recherche par code société de l'utilisateur"
    )
    user_client_id = filters.NumberFilter(
        field_name='user_id__client_id',
        help_text="Filtrer par client_id de l'utilisateur"
    )
    user_profil_id = filters.NumberFilter(
        field_name='user_id__profil_id',
        help_text="Filtrer par profil_id de l'utilisateur"
    )
    user_fonction_id = filters.NumberFilter(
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
            'reponse', 'declaration_id', 'declaration_sujet',
            'declaration_statut_id', 'declaration_statut_description',
            'user_id', 'user_nom', 'user_prenom', 'user_email', 'user_login',
            'user_telephone', 'user_code_societe', 'user_client_id',
            'user_profil_id', 'user_fonction_id',
            'id_min', 'id_max', 'date_reponse_min', 'date_reponse_max', 'search'
        ]

class StarlinkDeclarationReponseAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkDeclarationReponse.objects.all()
    serializer_class_read = J_StarlinkDeclarationReponseSerializer
    serializer_class_write = I_StarlinkDeclarationReponseSerializer
    filterset_class = StarlinkDeclarationReponseFilter
    search_fields = [
        'reponse',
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
    ordering = ['-date_reponse', '-id']  # Ordre décroissant: les plus récentes en premier
    permit_list_expands = [
        'declaration_id',
        'declaration_id.declaration_type_id',
        'declaration_id.declaration_statut_id',
        'declaration_id.user_id',
        'declaration_statut_id',
        'user_id',
    ]
    
    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return self.serializer_class_read
        return self.serializer_class_write
    
    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.select_related(
            'declaration_id',
            'declaration_id__declaration_type_id',
            'declaration_id__declaration_statut_id',
            'declaration_id__user_id',
            'declaration_statut_id',
            'user_id'
        )
