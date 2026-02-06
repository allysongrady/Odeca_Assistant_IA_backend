import django_filters
from .models import vision_institution
from django.db.models import Q

class vision_institutionFilter(django_filters.FilterSet):
    # Filtres personnalisés pour les champs du representant
    # representant_nom = django_filters.CharFilter(method='filter_representant_nom', label='Nom du représentant')
    # representant_prenom = django_filters.CharFilter(method='filter_representant_prenom', label='Prénom du représentant')
    # representant_email = django_filters.CharFilter(method='filter_representant_email', label='Email du représentant')
    # representant_telephone = django_filters.CharFilter(method='filter_representant_telephone', label='Téléphone du représentant')
    # representant_email_pro = django_filters.CharFilter(method='filter_representant_email_pro', label='Email pro du représentant')
    
    class Meta:
        model = vision_institution
        fields = ['id', 'description', 'admin_id']
    
