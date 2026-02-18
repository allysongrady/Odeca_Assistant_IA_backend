"""
Author : franssen <franssen@mediabox.bi>
description : CRUD + bulk-create for MeteoFieldRequest
date : 2026-02-17
"""
from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django.db import transaction
from rest_framework.decorators import action


from .models import MeteoFieldRequest
from .serializers import (
    MeteoFieldRequestSerializer,
    InsertMeteoFieldRequestSerializer,
    BulkMeteoFieldRequestSerializer
)

from meteo_app.modules.meteo_acteur.models import MeteoActeur
from meteo_app.modules.meteo_indicator_measure.models import MeteoIndicatorMeasure
from localisation_app.modules.zones.models import syst_zones


class MeteoFieldRequestAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoFieldRequest.objects.all().order_by("-id")
    serializer_class_read = MeteoFieldRequestSerializer
    serializer_class_write = InsertMeteoFieldRequestSerializer

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = ["actor_id", "meteo_indicator_measure_id", "zone_id", "created_at"]
    search_fields = ["message"]
    ordering_fields = ["id", "created_at"]
    ordering = ["-id"]

    permit_list_expands = ["actor_id", "meteo_indicator_measure_id", "zone_id"]

    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update"]:
            return self.serializer_class_write
        return self.serializer_class_read

    @action(detail=False, methods=["post"], url_path="bulk-create")
    def bulk_create(self, request):
        """
        Body:
        {
          "actor_ids": [2],
          "meteo_indicator_measure_id": 65,
          "zone_id": 133,
          "formats": ["VIDEO","AUDIO","PHOTO","DRONE"],
          "message": "..."
        }
        """
        payload = BulkMeteoFieldRequestSerializer(data=request.data)
        payload.is_valid(raise_exception=True)
        data = payload.validated_data

        actor_ids = data["actor_ids"]
        measure_id = data["meteo_indicator_measure_id"]
        zone_id = data["zone_id"]
        formats = data.get("formats", [])
        message = data["message"]

        # validate FK existence
        if not MeteoIndicatorMeasure.objects.filter(id=measure_id).exists():
            return Response({"detail": f"meteo_indicator_measure_id={measure_id} introuvable."}, status=400)

        if not syst_zones.objects.filter(**{syst_zones._meta.pk.name: zone_id}).exists():
            return Response({"detail": f"zone_id={zone_id} introuvable."}, status=400)

        existing = set(
            MeteoActeur.objects.filter(acteur_id__in=actor_ids).values_list("acteur_id", flat=True)
        )
        missing = [x for x in actor_ids if x not in existing]
        if missing:
            return Response({"detail": f"actor_ids introuvables: {missing}"}, status=400)

        to_create = [
            MeteoFieldRequest(
                actor_id_id=aid,
                meteo_indicator_measure_id_id=measure_id,
                zone_id_id=zone_id,
                formats=formats,
                message=message
            )
            for aid in actor_ids
        ]

        with transaction.atomic():
            created = MeteoFieldRequest.objects.bulk_create(to_create)

        out = MeteoFieldRequestSerializer(created, many=True).data
        return Response({"created_count": len(created), "results": out}, status=status.HTTP_201_CREATED)


    @action(detail=False, methods=["get"], url_path="by-measure")
    def by_measure(self, request):
        measure_id = request.query_params.get("meteo_indicator_measure_id", None)

        if not measure_id:
            return Response(
                {"detail": "Paramètre 'meteo_indicator_measure_id' est obligatoire. Ex: ?meteo_indicator_measure_id=65"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            measure_id = int(measure_id)
        except ValueError:
            return Response({"detail": "meteo_indicator_measure_id doit être un entier."}, status=400)

        qs = self.get_queryset().filter(meteo_indicator_measure_id_id=measure_id)

        # Pagination DRF
        page = self.paginate_queryset(qs)
        if page is not None:
            ser = self.get_serializer(page, many=True)
            return self.get_paginated_response(ser.data)

        ser = self.get_serializer(qs, many=True)
        return Response(ser.data, status=status.HTTP_200_OK)
