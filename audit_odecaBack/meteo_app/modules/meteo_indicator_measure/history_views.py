"""
Author: Fixed (final v2)
description: ViewSet MeteoAlertHistory (model fields: zone/province/commune/...)
Date: 2026-02-15
"""

from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Count
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .history_models import MeteoAlertHistory
from .serialisers import MeteoAlertHistorySerializer


class MeteoAlertHistoryAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoAlertHistory.objects.all().order_by('-created_at')
    serializer_class_read = MeteoAlertHistorySerializer
    serializer_class_write = MeteoAlertHistorySerializer

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = [
        'indicator_measure',
        'province',
        'commune',
        'commune__PROVINCE_ID',
        'zone',
        'zone__COMMUNE_ID',
        'zone__COMMUNE_ID__PROVINCE_ID',
        'colline',
        'colline__ZONE_ID',
        'colline__ZONE_ID__COMMUNE_ID',
        'colline__ZONE_ID__COMMUNE_ID__PROVINCE_ID',
        'admin',
        'admin__profil_id',
        'admin__fonction_id',
        'alert',
        'meteo_status_action',
        'indicator_type_source',
    ]

    permit_list_expands = [
        'indicator_measure',
        'province',
        'commune',
        'commune.PROVINCE_ID',
        'zone',
        'zone.COMMUNE_ID',
        'zone.COMMUNE_ID.PROVINCE_ID',
        'colline',
        'colline.ZONE_ID',
        'colline.ZONE_ID.COMMUNE_ID',
        'colline.ZONE_ID.COMMUNE_ID.PROVINCE_ID',
        'admin',
        'admin.profil_id',
        'admin.fonction_id',
        'alert',
        'meteo_status_action',
        'indicator_type_source',
    ]

    search_fields = [
        'indicator_measure__quality',
        'province__PROVINCE_NAME',
        'province__OBJECTIF',
        'province__PROVINCE_LONGITUDE',
        'commune__COMMUNE_NAME',
        'commune__PROVINCE_ID__PROVINCE_NAME',
        'commune__PROVINCE_ID__OBJECTIF',
        'commune__PROVINCE_ID__PROVINCE_LONGITUDE',
        'zone__ZONE_NAME',
        'zone__COMMUNE_ID__COMMUNE_NAME',
        'zone__COMMUNE_ID__PROVINCE_ID__PROVINCE_NAME',
        'zone__COMMUNE_ID__PROVINCE_ID__OBJECTIF',
        'zone__COMMUNE_ID__PROVINCE_ID__PROVINCE_LONGITUDE',
        'zone__LATITUDE',
        'zone__LONGITUDE',
        'colline__COLLINE_NAME',
        'colline__ZONE_ID__ZONE_NAME',
        'colline__ZONE_ID__COMMUNE_ID__COMMUNE_NAME',
        'colline__ZONE_ID__COMMUNE_ID__PROVINCE_ID__PROVINCE_NAME',
        'colline__ZONE_ID__COMMUNE_ID__PROVINCE_ID__OBJECTIF',
        'colline__ZONE_ID__COMMUNE_ID__PROVINCE_ID__PROVINCE_LONGITUDE',
        'colline__ZONE_ID__LATITUDE',
        'colline__ZONE_ID__LONGITUDE',
        'colline__LATITUDE',
        'colline__LONGITUDE',
        'admin__log_in',
        'admin__password',
        'admin__prenom',
        'admin__telephone',
        'admin__email_pro',
        'admin__profil_id__profil_descr',
        'admin__profil_id__code_societe',
        'admin__fonction_id__description',
        'admin__fonction_id__code_societe',
        'admin__code_societe',
        'admin__color',
        'alert__code',
        'alert__label',
        'level',
        'meteo_status_action__label',
        'indicator_type_source__label',
    ]

    ordering_fields = ['id', 'created_at', 'effective_from', 'effective_to', 'level']
    ordering = ['-created_at']

    def get_serializer_context(self):
        context = super().get_serializer_context()
        context['request'] = self.request
        return context

    def initial(self, request, *args, **kwargs):
        qd = request._request.GET.copy()
        expand = (qd.get('expand', '') or '').strip()
        if expand:
            mapping = {
                'indicator_measure_id': 'indicator_measure',
                'province_id': 'province',
                'commune_id': 'commune',
                'zone_id': 'zone',
                'colline_id': 'colline',
                'admin_id': 'admin',
                'alert_id': 'alert',
                'meteo_status_action_id': 'meteo_status_action',
                'indicator_type_source_id': 'indicator_type_source',
            }
            parts = [p.strip() for p in expand.split(',') if p.strip()]
            parts = [mapping.get(p, p) for p in parts]
            qd['expand'] = ','.join(parts)
            request._request.GET = qd

        super().initial(request, *args, **kwargs)

    def get_queryset(self):
        qs = super().get_queryset()

        expand_param = (self.request.query_params.get('expand', '') or '').strip()
        if not expand_param:
            return qs

        expand_fields = {x.strip() for x in expand_param.split(',') if x.strip()}

        fk_fields = {
            'indicator_measure',
            'province',
            'commune',
            'zone',
            'colline',
            'admin',
            'alert',
            'meteo_status_action',
            'indicator_type_source',
        }

        to_select = [f for f in expand_fields if f in fk_fields]
        if to_select:
            qs = qs.select_related(*set(to_select))

        return qs

    @action(detail=False, methods=['get'])
    def by_level(self, request):
        stats_qs = self.get_queryset().values('level').annotate(count=Count('id')).order_by('-count')
        return Response({'status': 'success', 'data': list(stats_qs)})

    @action(detail=False, methods=['get'])
    def by_location(self, request):
        # On reçoit des ids numériques via query params
        province_id = request.query_params.get('province_id')
        commune_id = request.query_params.get('commune_id')
        zone_id = request.query_params.get('zone_id')
        colline_id = request.query_params.get('colline_id')

        qs = self.get_queryset()

        if province_id:
            qs = qs.filter(province_id=province_id)
        if commune_id:
            qs = qs.filter(commune_id=commune_id)
        if zone_id:
            qs = qs.filter(zone_id=zone_id)
        if colline_id:
            qs = qs.filter(colline_id=colline_id)

        stats = qs.values('province_id', 'commune_id', 'zone_id', 'colline_id', 'level') \
                  .annotate(count=Count('id')).order_by('-count')

        return Response({'status': 'success', 'data': list(stats)})

    @action(detail=False, methods=['get'])
    def active_alerts(self, request):
        qs = self.get_queryset().filter(effective_to__isnull=True)
        page = self.paginate_queryset(qs)
        if page is not None:
            ser = self.get_serializer(page, many=True)
            return self.get_paginated_response(ser.data)

        ser = self.get_serializer(qs, many=True)
        return Response({'status': 'success', 'count': qs.count(), 'data': ser.data})

    @action(detail=False, methods=['get'])
    def by_measure(self, request):
        measure_id = request.query_params.get('measure_id')
        if not measure_id:
            return Response(
                {'status': 'error', 'message': 'measure_id est requis'},
                status=status.HTTP_400_BAD_REQUEST
            )

        # champ relationnel: indicator_measure => id brut: indicator_measure_id
        qs = self.get_queryset().filter(indicator_measure_id=measure_id)

        page = self.paginate_queryset(qs)
        if page is not None:
            ser = self.get_serializer(page, many=True)
            return self.get_paginated_response(ser.data)

        ser = self.get_serializer(qs, many=True)
        return Response({'status': 'success', 'count': qs.count(), 'data': ser.data})

    @action(detail=True, methods=['post'])
    def close_alert(self, request, pk=None):
        from django.utils import timezone

        obj = self.get_object()
        if obj.effective_to is not None:
            return Response(
                {'status': 'error', 'message': 'Cette alerte est déjà fermée.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        obj.effective_to = timezone.now()
        obj.save(update_fields=['effective_to'])

        return Response({
            'status': 'success',
            'id': obj.id,
            'effective_to': obj.effective_to,
            'message': 'Alerte fermée avec succès'
        })