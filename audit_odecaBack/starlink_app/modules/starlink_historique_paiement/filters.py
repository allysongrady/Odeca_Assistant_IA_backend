"""Filtres pour l'historique des paiements."""
import django_filters
from .models import StarlinkHistoriquePaiement


class StarlinkHistoriquePaiementFilter(django_filters.FilterSet):
    """Filtres pour l'historique des paiements."""

    # Filtres par date
    date_action = django_filters.DateTimeFilter(
        field_name='date_action'
    )
    date_action__gte = django_filters.DateTimeFilter(
        field_name='date_action',
        lookup_expr='gte'
    )
    date_action__lte = django_filters.DateTimeFilter(
        field_name='date_action',
        lookup_expr='lte'
    )
    date_action__range = django_filters.DateTimeFromToRangeFilter(
        field_name='date_action'
    )
    year = django_filters.NumberFilter(
        field_name='date_action',
        lookup_expr='year'
    )
    month = django_filters.NumberFilter(
        field_name='date_action',
        lookup_expr='month'
    )

    # Filtres par action
    action = django_filters.ChoiceFilter(
        field_name='action',
        choices=StarlinkHistoriquePaiement.ACTION_CHOICES
    )

    # Filtres par foreign keys
    paiement_id = django_filters.NumberFilter(field_name='paiement_id')
    user_id = django_filters.NumberFilter(field_name='user_id')

    # Filtres par montant
    montant_avant__gte = django_filters.NumberFilter(
        field_name='montant_avant',
        lookup_expr='gte'
    )
    montant_apres__gte = django_filters.NumberFilter(
        field_name='montant_apres',
        lookup_expr='gte'
    )

    # Filtre par numéro de facture
    num_facture = django_filters.CharFilter(
        field_name='num_facture',
        lookup_expr='icontains'
    )

    class Meta:
        model = StarlinkHistoriquePaiement
        fields = [
            'date_action',
            'paiement_id',
            'action',
            'user_id',
            'year',
            'month',
            'num_facture',
        ]
