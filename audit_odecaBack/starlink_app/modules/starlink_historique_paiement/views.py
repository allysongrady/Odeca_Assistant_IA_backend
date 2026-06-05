from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django.db.models import Q
from .models import StarlinkHistoriquePaiement
from .serialisers import StarlinkHistoriquePaiementSerializer


class StarlinkHistoriquePaiementFilter(filters.FilterSet):
    paiement_id = filters.NumberFilter(help_text="Filtrer par ID du paiement")
    paiement_id__facture_id = filters.NumberFilter(
        field_name='paiement_id__facture_id',
        help_text="Filtrer par ID de la facture liée au paiement"
    )
    user_id = filters.NumberFilter(help_text="Filtrer par ID de l'utilisateur")
    commentaire = filters.CharFilter(lookup_expr='icontains', help_text="Recherche dans le commentaire")
    date_insertion_min = filters.DateTimeFilter(field_name='date_insertion', lookup_expr='gte')
    date_insertion_max = filters.DateTimeFilter(field_name='date_insertion', lookup_expr='lte')
    date_validation_min = filters.DateTimeFilter(field_name='date_validation', lookup_expr='gte')
    date_validation_max = filters.DateTimeFilter(field_name='date_validation', lookup_expr='lte')
    search = filters.CharFilter(method='filter_search', help_text="Recherche globale")

    def filter_search(self, queryset, name, value):
        if value:
            return queryset.filter(Q(commentaire__icontains=value))
        return queryset

    class Meta:
        model = StarlinkHistoriquePaiement
        fields = [
            'paiement_id', 'paiement_id__facture_id', 'user_id', 'commentaire',
            'date_insertion_min', 'date_insertion_max',
            'date_validation_min', 'date_validation_max', 'search',
        ]


class StarlinkHistoriquePaiementViewSet(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkHistoriquePaiement.objects.select_related(
        'paiement_id', 'user_id'
    ).all()
    serializer_class = StarlinkHistoriquePaiementSerializer
    filterset_class = StarlinkHistoriquePaiementFilter
    search_fields = ['commentaire']
    ordering_fields = ['id', 'date_insertion', 'date_validation']
    ordering = ['-date_insertion']
    http_method_names = ['get', 'head', 'options']  # lecture seule
    permit_list_expands = ['paiement_id', 'user_id']
