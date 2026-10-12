import django_filters
from .models import VFicheResume


class VFicheResumeFilter(django_filters.FilterSet):
    province = django_filters.CharFilter(lookup_expr="icontains")
    district = django_filters.CharFilter(lookup_expr="icontains")
    commune = django_filters.CharFilter(lookup_expr="icontains")
    site = django_filters.CharFilter(lookup_expr="icontains")
    numero_kit = django_filters.CharFilter(lookup_expr="icontains")

    class Meta:
        model = VFicheResume
        fields = ["statut", "decision_acceptation", "province", "district"]