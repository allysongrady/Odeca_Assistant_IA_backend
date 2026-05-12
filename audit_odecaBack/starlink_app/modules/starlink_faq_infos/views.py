from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django.db.models import Q
from .models import StarlinkFaqInfos
from .serialisers import J_StarlinkFaqInfosSerializer, I_StarlinkFaqInfosSerializer


class StarlinkFaqInfosFilter(filters.FilterSet):
    type_question_id = filters.NumberFilter(field_name='type_question_id')
    description = filters.CharFilter(lookup_expr='icontains')
    search = filters.CharFilter(method='filter_search')

    def filter_search(self, queryset, name, value):
        return queryset.filter(
            Q(description__icontains=value) |
            Q(type_question_id__description__icontains=value)
        ) if value else queryset

    class Meta:
        model = StarlinkFaqInfos
        fields = ['type_question_id', 'description', 'search']


class StarlinkFaqInfosAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkFaqInfos.objects.select_related('type_question_id').all().order_by('id')
    serializer_class_read = J_StarlinkFaqInfosSerializer
    serializer_class_write = I_StarlinkFaqInfosSerializer
    filterset_class = StarlinkFaqInfosFilter
    search_fields = ['description', 'type_question_id__description']
    ordering_fields = ['id', 'type_question_id']
    ordering = ['id']
    permit_list_expands = ['type_question_id']

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return self.serializer_class_read
        return self.serializer_class_write
