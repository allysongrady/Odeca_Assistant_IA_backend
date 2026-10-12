import django_filters
from .models import Installation


class InstallationFilter(django_filters.FilterSet):
    numero_kit = django_filters.CharFilter(lookup_expr="icontains")

    class Meta:
        model = Installation
        fields = ["site_reference_id", "numero_kit", "actif"]