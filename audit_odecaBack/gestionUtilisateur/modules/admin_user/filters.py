import django_filters
from gestionUtilisateur.models import admin_user

# class admin_userFilter(django_filters.FilterSet):
#     exclude_profil_id = django_filters.NumberFilter(method='filter_exclude_profil')
#     exclude_fonction_id = django_filters.NumberFilter(method='filter_exclude_fonction')
#     class Meta:
#         model = admin_user
#         fields = ['admin_id', 'profil_id', 'log_in', 'code_societe', 'fonction_id']

#     def filter_exclude_profil(self, queryset, name, value):
#         return queryset.exclude(profil_id=value)

#     def filter_exclude_fonction(self, queryset, name, value):
#         return queryset.exclude(fonction_id=value)

import django_filters
from gestionUtilisateur.models import admin_user
from starlink_app.modules.starlink_client.models import StarlinkClient

class admin_userFilter(django_filters.FilterSet):

    exclude_profil_id = django_filters.NumberFilter(method='filter_exclude_profil')
    exclude_fonction_id = django_filters.NumberFilter(method='filter_exclude_fonction')

    client_type = django_filters.NumberFilter(method='filter_client_type')

    class Meta:
        model = admin_user
        fields = ['admin_id', 'profil_id', 'log_in', 'code_societe', 'fonction_id']

    def filter_exclude_profil(self, queryset, name, value):
        return queryset.exclude(profil_id=value)

    def filter_exclude_fonction(self, queryset, name, value):
        return queryset.exclude(fonction_id=value)

    def filter_client_type(self, queryset, name, value):
        client_ids = StarlinkClient.objects.filter(type_client=value).values_list('id', flat=True)
        return queryset.filter(client_id__in=client_ids)
