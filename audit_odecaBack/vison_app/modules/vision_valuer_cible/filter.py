import django_filters
from .models import vision_valuer_cible
class vision_valuer_cibleFilter(django_filters.FilterSet):
    class Meta:
        model = vision_valuer_cible
        fields = ['id_indicateur_cible',
    'id_indicateur_cible__id_indicateur_effet',
    'id_indicateur_cible__id_indicateur_effet__id_objectif',
    'id_indicateur_cible__id_indicateur_effet__id_objectif__id_pilier',
    'id_indicateur_cible__id_indicateur_effet__id_objectif__id_pilier__id_institution',
    'id_indicateur_cible__frequence_id',
    'id_indicateur_cible__responsable_id',
    'id_variable_cible',
    ]
