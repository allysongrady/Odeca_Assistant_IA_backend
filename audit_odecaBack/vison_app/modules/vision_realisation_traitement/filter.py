import django_filters
from .models import vision_realisation_traitement

class vision_realisation_traitementFilter(django_filters.FilterSet):
    date_insertion = django_filters.DateTimeFilter(field_name='date_insertion',lookup_expr='date')
    date_insertion__gte = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='gte')
    date_insertion__lte = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='lte')
    class Meta:
        model = vision_realisation_traitement
        fields = [
            'realisation_id',
            'realisation_id__valeur_cible_id',
            'realisation_id__valeur_cible_id__id_indicateur_cible',
            'realisation_id__valeur_cible_id__id_indicateur_cible__id_indicateur_effet',
            'realisation_id__valeur_cible_id__id_indicateur_cible__id_indicateur_effet__id_objectif',
            'realisation_id__valeur_cible_id__id_indicateur_cible__id_indicateur_effet__id_objectif__id_pilier',
            'realisation_id__valeur_cible_id__id_indicateur_cible__id_indicateur_effet__id_objectif__id_pilier__id_institution',
            'realisation_id__valeur_cible_id__id_indicateur_cible__frequence_id',
            'realisation_id__valeur_cible_id__id_indicateur_cible__responsable_id',
            'realisation_id__valeur_cible_id__id_variable_cible',
            'realisation_id__user_id',
            'realisation_id__user_id__profil_id',
            'realisation_id__user_id__fonction_id',
            'user_id__profil_id',
            'user_id__fonction_id',
            'statut_id',
    ]
