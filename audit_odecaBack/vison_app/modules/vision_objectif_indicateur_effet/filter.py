import django_filters
from .models import vision_objectif_indicateur_effet

class vision_objectif_indicateur_effetFilter(django_filters.FilterSet):
    class Meta:
        model = vision_objectif_indicateur_effet
        fields = [
            "id_objectif",
            "id_indicateur_effet",
            "code",
            "id_objectif__id_pilier",
            "id_objectif__id_pilier__id_institution",
        ]
