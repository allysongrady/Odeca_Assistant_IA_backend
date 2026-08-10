import django_filters
from .models import starlink_abonnement_paiement


class StarlinkAbonnementPaiementFilter(django_filters.FilterSet):

    # Filtres par date
    date_insertion = django_filters.DateTimeFilter(field_name='date_insertion')
    date_insertion__gte = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='gte')
    date_insertion__lte = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='lte')
    date_insertion__range = django_filters.DateTimeFromToRangeFilter(field_name='date_insertion')
    year = django_filters.NumberFilter(field_name='date_insertion', lookup_expr='year')


    # Filtres par montant
    montant = django_filters.NumberFilter(field_name='montant')
    montant__gte = django_filters.NumberFilter(field_name='montant', lookup_expr='gte')
    montant__lte = django_filters.NumberFilter(field_name='montant', lookup_expr='lte')
    montant__range = django_filters.RangeFilter(field_name='montant')

    # Filtres par texte
    code_client = django_filters.CharFilter(field_name='code_client', lookup_expr='icontains')
    commentaire = django_filters.CharFilter(field_name='commentaire', lookup_expr='icontains')

    # Filtres par foreign keys
    client_id = django_filters.NumberFilter(field_name='client_id')
    user_id = django_filters.NumberFilter(field_name='user_id')
    client_kit_abonnement_id = django_filters.NumberFilter(field_name='client_kit_abonnement_id')
    echeance_id = django_filters.NumberFilter(field_name='echeance_id')
    statut_validation_paiement_id = django_filters.NumberFilter(field_name='statut_validation_paiement_id')
    source = django_filters.NumberFilter(field_name='source')
    type_abonnement_id = django_filters.NumberFilter(field_name='type_abonnement_id')

    # Filtres par nom des foreign keys (recherche dans les champs liés)
    client_nom = django_filters.CharFilter(field_name='client_id__nom', lookup_expr='icontains')
    echeance_description = django_filters.CharFilter(field_name='echeance_id__description', lookup_expr='icontains')
    statut_validation_description = django_filters.CharFilter(field_name='statut_validation_paiement_id__description', lookup_expr='icontains')
    type_abonnement_description = django_filters.CharFilter(field_name='type_abonnement_id__description', lookup_expr='icontains')

    # Filtre par statut du client_kit_abonnement
    client_kit_abonnement_statut = django_filters.NumberFilter(field_name='client_kit_abonnement_id__statut')

    class Meta:
        model = starlink_abonnement_paiement
        fields = [
            'date_insertion',
            'client_id',
            'code_client',
            'montant',
            'commentaire',
            'user_id',
            'client_kit_abonnement_id',
            'type_abonnement_id',
            'echeance_id',
            'statut_validation_paiement_id',
            'source',
            'year',
        ]

        # Ajout des filterset_fields pour les relations complexes
        filterset_fields = [
            'client_id',
            'client_id__type_client',
            'client_id__nature_client_id',
            'user_id',
            'user_id__profil_id',
            'user_id__fonction_id',
            'client_kit_abonnement_id',
            'client_kit_abonnement_id__type_kit',
            'client_kit_abonnement_id__type_abonnement',
            'client_kit_abonnement_id__client_id',
            'client_kit_abonnement_id__client_id__type_client',
            'client_kit_abonnement_id__client_id__nature_client_id',
            'client_kit_abonnement_id__statut',
            'echeance_id',
            'statut_validation_paiement_id',
            'source',
            'type_abonnement_id',
            'type_abonnement_id__description',
        ]
