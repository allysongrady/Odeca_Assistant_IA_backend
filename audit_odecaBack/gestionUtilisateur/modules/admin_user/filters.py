import django_filters
from gestionUtilisateur.models import admin_user

class admin_userFilter(django_filters.FilterSet):
    exclude_profil_id = django_filters.NumberFilter(method='filter_exclude_profil')
    exclude_fonction_id = django_filters.NumberFilter(method='filter_exclude_fonction')

    class Meta:
        model = admin_user
        fields = ['admin_id', 'profil_id', 'log_in', 'code_societe', 'fonction_id',"client_id", 'client_id__type_client', 'client_id__nature_client_id']

    def filter_exclude_profil(self, queryset, name, value):
        return queryset.exclude(profil_id=value)

    def filter_exclude_fonction(self, queryset, name, value):
        return queryset.exclude(fonction_id=value)

