from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django.db.models import Q
from .models import StarlinkFaqTypeQuestion
from .serialisers import J_StarlinkFaqTypeQuestionSerializer, I_StarlinkFaqTypeQuestionSerializer


class StarlinkFaqTypeQuestionFilter(filters.FilterSet):
    description = filters.CharFilter(lookup_expr='icontains')
    search = filters.CharFilter(method='filter_search')

    def filter_search(self, queryset, name, value):
        return queryset.filter(Q(description__icontains=value)) if value else queryset

    class Meta:
        model = StarlinkFaqTypeQuestion
        fields = ['description', 'search']


class StarlinkFaqTypeQuestionAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkFaqTypeQuestion.objects.all().order_by('id')
    serializer_class_read = J_StarlinkFaqTypeQuestionSerializer
    serializer_class_write = I_StarlinkFaqTypeQuestionSerializer
    filterset_class = StarlinkFaqTypeQuestionFilter
    search_fields = ['description']
    ordering_fields = ['id', 'description']
    ordering = ['id']

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return self.serializer_class_read
        return self.serializer_class_write
