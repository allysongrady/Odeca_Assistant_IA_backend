from rest_framework import viewsets
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django.db.models import Q
from .models import StarlinkClient
from .serialisers import J_StarlinkClientSerializer, I_StarlinkClientSerializer, StarlinkClientReadSerializer

class StarlinkClientFilter(filters.FilterSet):
    # Filtres de recherche
    nom = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par nom (insensible à la casse)")
    email = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par email (insensible à la casse)")
    telephone = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par téléphone (insensible à la casse)")
    code = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par code (insensible à la casse)")
    code_new = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par nouveau code (insensible à la casse)")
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
                Q(code__icontains=value) |
                Q(code_new__icontains=value) |
                Q(personne_contact__icontains=value) |
                Q(nif__icontains=value) |
                Q(type_client__description__icontains=value) |
                Q(nature_client_id__description__icontains=value)
            )
        return queryset
    
    class Meta:
        model = StarlinkClient
        fields = [
            'nom', 'email', 'telephone', 'code', 'code_new', 'personne_contact', 'nif',
            'type_client', 'type_client_description', 'nature_client_id', 'nature_client_description',
            'id_min', 'id_max', 'search'
        ]

class StarlinkClientAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkClient.objects.all()
    serializer_class_read = StarlinkClientReadSerializer  # Utilise le serializer qui inclut code_new
    serializer_class_write = I_StarlinkClientSerializer   # Utilise le serializer sans code_new pour création
    filterset_class = StarlinkClientFilter
    search_fields = [
        'nom', 'email', 'telephone', 'code', 'code_new', 'personne_contact', 'nif',
        'type_client__description', 'nature_client_id__description'
    ]
    ordering_fields = ['id', 'nom', 'email', 'telephone', 'code', 'code_new', 'type_client', 'nature_client_id']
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