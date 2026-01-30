import django_filters
from gestionUtilisateur.models import admin_user

class admin_userFilter(django_filters.FilterSet):
    exclude_profil_id = django_filters.NumberFilter(field_name='profil_id', lookup_expr='ne')
    exclude_fonction_id = django_filters.NumberFilter(field_name='fonction_id', lookup_expr='ne')
    class Meta:
        model = admin_user_new
        fields = ['profil_id','log_in',"code_societe","fonction_id","exclude_profil_id","exclude_fonction_id"]
