import django_filters
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin

from .models import starlink_type_mouvement
from .serialisers import I_starlink_type_mouvementSerializer


class StarlinkTypeMouvementFilter(django_filters.FilterSet):
    sens = django_filters.ChoiceFilter(
        choices=(('E', 'Entrée'), ('S', 'Sortie')),
        method='filter_sens',
        label='Sens (Entrée/Sortie)'
    )

    class Meta:
        model = starlink_type_mouvement
        fields = ['sens']

    def filter_sens(self, queryset, name, value):
        return queryset.filter(code__istartswith=value)


class starlink_type_mouvementAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = starlink_type_mouvement.objects.all().order_by('id')
    serializer_class = I_starlink_type_mouvementSerializer
    search_fields = ['description', 'code', 'label']
    filterset_class = StarlinkTypeMouvementFilter