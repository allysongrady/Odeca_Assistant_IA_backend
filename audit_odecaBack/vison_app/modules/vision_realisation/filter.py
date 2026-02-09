import django_filters
from .models import vision_realisation

class vision_realisationFilter(django_filters.FilterSet):
    class Meta:
        model = vision_realisation
        fields = [
            # 'valeur_cible_id',
            # 'valeur_cible_id__id_indicateur_cible',
            # 'valeur_cible_id__id_indicateur_cible__id_indicateur_effet',
            # 'valeur_cible_id__id_indicateur_cible__id_indicateur_effet__id_objectif',
            # 'valeur_cible_id__id_indicateur_cible__id_indicateur_effet__id_objectif__id_pilier',
            # 'valeur_cible_id__id_indicateur_cible__id_indicateur_effet__id_objectif__id_pilier__id_institution',
            # 'valeur_cible_id__id_indicateur_cible__frequence_id',
            # 'valeur_cible_id__id_indicateur_cible__responsable_id',
            # 'valeur_cible_id__id_variable_cible',
            'user_id',
            'user_id__profil_id',
            'user_id__fonction_id',
            'statut_id',
        ]
