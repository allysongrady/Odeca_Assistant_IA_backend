import django_filters
from .models import vision_institution
from django.db.models import Q

class vision_institutionFilter(django_filters.FilterSet):
    # Filtres personnalisés pour les champs du representant
    representant_nom = django_filters.CharFilter(method='filter_representant_nom', label='Nom du représentant')
    representant_prenom = django_filters.CharFilter(method='filter_representant_prenom', label='Prénom du représentant')
    representant_email = django_filters.CharFilter(method='filter_representant_email', label='Email du représentant')
    representant_telephone = django_filters.CharFilter(method='filter_representant_telephone', label='Téléphone du représentant')
    representant_email_pro = django_filters.CharFilter(method='filter_representant_email_pro', label='Email pro du représentant')
    
    class Meta:
        model = vision_institution
        fields = ['id', 'description', 'code']
    
    def filter_representant_nom(self, queryset, name, value):
        from gestionUtilisateur.modules.admin_user.models import admin_user_new
        codes = admin_user_new.objects.filter(nom__icontains=value).values_list('code_societe', flat=True)
        return queryset.filter(code__in=codes)
    
    def filter_representant_prenom(self, queryset, name, value):
        from gestionUtilisateur.modules.admin_user.models import admin_user_new
        codes = admin_user_new.objects.filter(prenom__icontains=value).values_list('code_societe', flat=True)
        return queryset.filter(code__in=codes)
    
    def filter_representant_email(self, queryset, name, value):
        from gestionUtilisateur.modules.admin_user.models import admin_user_new
        codes = admin_user_new.objects.filter(log_in__icontains=value).values_list('code_societe', flat=True)
        return queryset.filter(code__in=codes)
    
    def filter_representant_telephone(self, queryset, name, value):
        from gestionUtilisateur.modules.admin_user.models import admin_user_new
        codes = admin_user_new.objects.filter(telephone__icontains=value).values_list('code_societe', flat=True)
        return queryset.filter(code__in=codes)
    
    def filter_representant_email_pro(self, queryset, name, value):
        from gestionUtilisateur.modules.admin_user.models import admin_user_new
        codes = admin_user_new.objects.filter(email_pro__icontains=value).values_list('code_societe', flat=True)
        return queryset.filter(code__in=codes)
