import django_filters
from .models import vision_indicateur_cible
class vision_indicateur_cibleFilter(django_filters.FilterSet):
    class Meta:
        model = vision_indicateur_cible
        fields = ['id_indicateur_effet',
        'id_indicateur_effet__id_objectif',
        'id_indicateur_effet__id_objectif__id_pilier',
        'id_indicateur_effet__id_objectif__id_pilier__id_institution',
        'frequence_id',
        'responsable_id',
        'code',
        'id_variable_cible',
        'id_objectif'
    ]
