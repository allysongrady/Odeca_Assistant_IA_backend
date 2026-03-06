import django_filters
from .models import starlink_kit_contenu_box

class starlink_kit_contenu_boxFilter(django_filters.FilterSet):
    class Meta:
        model = starlink_kit_contenu_box
        fields = [
                "type_kit_id",
                ]
