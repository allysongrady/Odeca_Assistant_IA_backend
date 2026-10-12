import django_filters
from .models import StarlinkClientKitAbonnement
from starlink_app.modules.starlink_abonnement_paiement.models import starlink_abonnement_paiement

class StarlinkClientKitAbonnementFilter(django_filters.FilterSet):
    code_client = django_filters.CharFilter(lookup_expr='icontains')
    service_line = django_filters.CharFilter(lookup_expr='icontains')
    site = django_filters.CharFilter(lookup_expr='icontains')

    # Filtre pour le statut (SmallIntegerField) : 1=Actif, 0=Inactif
    statut = django_filters.NumberFilter(field_name='statut', lookup_expr='exact')

    # Filtre pour le statut_abonnement : 1=Payé en avance, 2=Sponsor
    statut_abonnement = django_filters.NumberFilter(field_name='statut_abonnement', lookup_expr='exact')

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

    # Filtre kits NON payés pour une échéance donnée
    # Usage : ?non_payer=1&echeance_id=5
    non_payer = django_filters.NumberFilter(method='filter_non_payer', label='Kits non payés (1=oui)')
    echeance_id = django_filters.NumberFilter(method='filter_echeance', label='Échéance (utilisé avec non_payer)')

    def filter_non_payer(self, queryset, name, value):
        """Exclut les kits qui ont déjà un paiement validé (statut=1) pour l'échéance donnée."""
        if value == 1:
            echeance_id = self.data.get('echeance_id')
            filtres = {'statut_validation_paiement_id': 1}
            if echeance_id:
                filtres['echeance_id'] = echeance_id
            kits_payes_ids = starlink_abonnement_paiement.objects.filter(
                **filtres
            ).values_list('client_kit_abonnement_id', flat=True).distinct()
            return queryset.exclude(id__in=kits_payes_ids)
        return queryset

    def filter_echeance(self, queryset, name, value):
        # Géré dans filter_non_payer, on ne filtre pas directement ici
        return queryset

    class Meta:
        model = StarlinkClientKitAbonnement
        fields = [
            'code_client', 'service_line', 'site', 'type_kit', 'type_abonnement',
            'client_id', 'statut', 'statut_abonnement', 'gestionnaire_id', 'log_in', 'profil_id',
            'non_payer', 'echeance_id',
        ]