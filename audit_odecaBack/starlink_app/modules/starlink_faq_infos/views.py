from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django.db.models import Q
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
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

    def _handle_files(self, request, instance):
        """Gère l'upload des fichiers image et vidéo."""
        updated = False
        if 'path_image' in request.FILES:
            instance.path_image = request.FILES['path_image']
            updated = True
        if 'path_video' in request.FILES:
            instance.path_video = request.FILES['path_video']
            updated = True
        if updated:
            instance.save(update_fields=[
                f for f in ['path_image', 'path_video']
                if f in request.FILES
            ])

    def create(self, request, *args, **kwargs):
        try:
            serializer = self.serializer_class_write(data=request.data)
            serializer.is_valid(raise_exception=True)
            instance = serializer.save()
            self._handle_files(request, instance)
            instance.refresh_from_db()
            return Response(
                J_StarlinkFaqInfosSerializer(instance, context={'request': request}).data,
                status=status.HTTP_201_CREATED
            )
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def update(self, request, *args, **kwargs):
        try:
            partial = kwargs.pop('partial', False)
            instance = get_object_or_404(StarlinkFaqInfos, pk=kwargs['pk'])
            serializer = self.serializer_class_write(instance, data=request.data, partial=partial)
            serializer.is_valid(raise_exception=True)
            instance = serializer.save()
            self._handle_files(request, instance)
            instance.refresh_from_db()
            return Response(
                J_StarlinkFaqInfosSerializer(instance, context={'request': request}).data
            )
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def partial_update(self, request, *args, **kwargs):
        kwargs['partial'] = True
        return self.update(request, *args, **kwargs)
