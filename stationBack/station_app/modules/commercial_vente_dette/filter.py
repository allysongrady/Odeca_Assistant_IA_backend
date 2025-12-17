import django_filters
from .models import commercial_vente_dette


class commercial_vente_detteFilter(django_filters.FilterSet):
    class Meta:
        model = commercial_vente_dette
        fields = [ 'vente_id']
