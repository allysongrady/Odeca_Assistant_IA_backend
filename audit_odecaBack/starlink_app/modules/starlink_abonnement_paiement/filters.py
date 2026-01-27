import django_filters
from django_filters import rest_framework as filters
from django.db import models
from .models import StarlinkAbonnementPaiement

class StarlinkAbonnementPaiementFilter(filters.FilterSet):
    # Filtres par dates
    date_insertion = django_filters.DateTimeFilter(field_name='date_insertion')
    date_insertion__gte = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='gte')
    date_insertion__lte = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='lte')
    date_insertion__range = django_filters.DateTimeFromToRangeFilter(field_name='date_insertion')
    
    date_debut = django_filters.DateFilter(field_name='date_debut')
    date_debut__gte = django_filters.DateFilter(field_name='date_debut', lookup_expr='gte')
    date_debut__lte = django_filters.DateFilter(field_name='date_debut', lookup_expr='lte')
    date_debut__range = django_filters.DateFromToRangeFilter(field_name='date_debut')
    
    date_fin = django_filters.DateFilter(field_name='date_fin')
    date_fin__gte = django_filters.DateFilter(field_name='date_fin', lookup_expr='gte')
    date_fin__lte = django_filters.DateFilter(field_name='date_fin', lookup_expr='lte')
    date_fin__range = django_filters.DateFromToRangeFilter(field_name='date_fin')
    
    # Filtres par montant
    montant = django_filters.NumberFilter(field_name='montant')
    montant__gte = django_filters.NumberFilter(field_name='montant', lookup_expr='gte')
    montant__lte = django_filters.NumberFilter(field_name='montant', lookup_expr='lte')
    montant__range = django_filters.RangeFilter(field_name='montant')
    
    # Filtres par client
    client_id = django_filters.NumberFilter(field_name='client__id')
    code_client = django_filters.CharFilter(field_name='code_client', lookup_expr='icontains')
    
    # Filtres par abonnement client kit
    client_kit_abonnement_id = django_filters.NumberFilter(field_name='client_kit_abonnement__id')
    client_kit_abonnement__code_abonnement = django_filters.CharFilter(field_name='client_kit_abonnement__code_abonnement', lookup_expr='icontains')
    
    # Filtres par utilisateur
    user_id = django_filters.NumberFilter(field_name='user__id')
    user__username = django_filters.CharFilter(field_name='user__username', lookup_expr='icontains')
    
    # Filtre par commentaire
    commentaire = django_filters.CharFilter(field_name='commentaire', lookup_expr='icontains')
    
    # Filtre pour les paiements avec/sans document
    has_document = django_filters.BooleanFilter(method='filter_has_document')
    
    class Meta:
        model = StarlinkAbonnementPaiement
        fields = [
            'id', 'client', 'code_client', 'client_kit_abonnement', 'user', 'commentaire',
            'date_insertion', 'date_debut', 'date_fin', 'montant'
        ]
    
    def filter_has_document(self, queryset, name, value):
        if value is True:
            return queryset.exclude(path__isnull=True).exclude(path__exact='')
        elif value is False:
            return queryset.filter(models.Q(path__isnull=True) | models.Q(path__exact=''))
        return queryset