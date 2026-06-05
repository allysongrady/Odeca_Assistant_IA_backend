from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django.db.models import Q
from .models import starlink_facture_statut
from .serialisers import J_starlink_facture_statutSerializer, I_starlink_facture_statutSerializer


class starlink_facture_statutFilter(filters.FilterSet):
    description = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par description")
    description_exact = filters.CharFilter(field_name='description', lookup_expr='exact', help_text="Description exacte")
    id_min = filters.NumberFilter(field_name='id', lookup_expr='gte', help_text="ID minimum")
    id_max = filters.NumberFilter(field_name='id', lookup_expr='lte', help_text="ID maximum")
    search = filters.CharFilter(method='filter_search', help_text="Recherche globale")

    def filter_search(self, queryset, name, value):
        if value:
            return queryset.filter(Q(description__icontains=value))
        return queryset

    class Meta:
        model = starlink_facture_statut
        fields = ['description', 'description_exact', 'id_min', 'id_max', 'search']


class starlink_facture_statutAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = starlink_facture_statut.objects.all()
    serializer_class_read = J_starlink_facture_statutSerializer
    serializer_class_write = I_starlink_facture_statutSerializer
    filterset_class = starlink_facture_statutFilter
    search_fields = ['description']
    ordering_fields = ['id', 'description']
    ordering = ['id']

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return self.serializer_class_read
        return self.serializer_class_write
