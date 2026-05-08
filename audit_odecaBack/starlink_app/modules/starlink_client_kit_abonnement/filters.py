import django_filters
from .models import StarlinkClientKitAbonnement

class StarlinkClientKitAbonnementFilter(django_filters.FilterSet):
    code_client = django_filters.CharFilter(lookup_expr='icontains')
    service_line = django_filters.CharFilter(lookup_expr='icontains')
    site = django_filters.CharFilter(lookup_expr='icontains')
    
    # Filtre pour le statut (SmallIntegerField)
    statut = django_filters.NumberFilter(field_name='statut', lookup_expr='exact')
    
    # Filtres pour le client
    client_id = django_filters.NumberFilter(field_name='client_id')
    client_id__nom = django_filters.CharFilter(field_name='client_id__nom', lookup_expr='icontains')
    client_id__prenom = django_filters.CharFilter(field_name='client_id__prenom', lookup_expr='icontains')
    client_id__email = django_filters.CharFilter(field_name='client_id__email', lookup_expr='icontains')

    # filtrer par gestionnaire
    gestionnaire_id = django_filters.NumberFilter(field_name='gestionnaire_id')
    
    # Filtre par email (log_in) du user du gestionnaire
    log_in = django_filters.CharFilter(field_name='gestionnaire_id__user_id__log_in', lookup_expr='iexact')
    
    # Filtre par profil_id du user du gestionnaire
    profil_id = django_filters.NumberFilter(field_name='gestionnaire_id__user_id__profil_id__profil_id')
    
    class Meta:
        model = StarlinkClientKitAbonnement
        fields = ['code_client', 'service_line', 'site', 'type_kit', 'type_abonnement', 'client_id', 'statut', 'gestionnaire_id', 'log_in', 'profil_id']