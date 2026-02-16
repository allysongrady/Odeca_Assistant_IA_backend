"""
Author : franssen <franssen@mediabox.bi>
description : Viewset pour meteo_alert_decisions + bulk create
date : 2026-02-16
"""
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from django.db import transaction

from cafe_app.utils import CustomPagination, DynamicExpandMixin

from .models import MeteoAlertDecision
from .serializers import (
    MeteoAlertDecisionSerializer,
    InsertMeteoAlertDecisionSerializer,
    BulkMeteoAlertDecisionSerializer,
)

from meteo_app.modules.meteo_acteur.models import MeteoActeur
from meteo_app.modules.meteo_alert.models import MeteoAlert
from meteo_app.modules.status_action.models import MeteoStatusAction


class MeteoAlertDecisionAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoAlertDecision.objects.all().select_related(
        "acteur_id",
        "alert_id",
        "meteo_status_action_id",
    )
    serializer_class_read = MeteoAlertDecisionSerializer
    serializer_class_write = InsertMeteoAlertDecisionSerializer

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = [
        "acteur_id",
        "alert_id",
        "meteo_status_action_id",
        "created_at",
    ]

    search_fields = ["comment"]
    ordering_fields = ["id", "created_at"]
    ordering = ["-id"]

    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update"]:
            return self.serializer_class_write
        return self.serializer_class_read

    @action(detail=False, methods=["post"], url_path="bulk-create")
    def bulk_create(self, request):
        """
        Body:
        {
          "acteur_id": [1,2,3],
          "alert_id": 1,
          "meteo_status_action_id": 1,
          "comment": "test"
        }
        """
        payload_ser = BulkMeteoAlertDecisionSerializer(data=request.data)
        payload_ser.is_valid(raise_exception=True)
        data = payload_ser.validated_data

        acteur_ids = sorted(set(data["acteur_id"]))
        alert_id = data["alert_id"]
        action_id = data["meteo_status_action_id"]
        comment = data["comment"]

        alert_pk_field = MeteoAlert._meta.pk.name

        # Valider l'alerte
        if not MeteoAlert.objects.filter(**{alert_pk_field: alert_id}).exists():
            return Response({"detail": f"alert_id={alert_id} introuvable."}, status=400)

        # Valider action
        if not MeteoStatusAction.objects.filter(id=action_id).exists():
            return Response({"detail": f"meteo_status_action_id={action_id} introuvable."}, status=400)

        # Valider acteurs
        existing_acteurs = set(
            MeteoActeur.objects.filter(acteur_id__in=acteur_ids).values_list("acteur_id", flat=True)
        )
        missing = [aid for aid in acteur_ids if aid not in existing_acteurs]
        if missing:
            return Response({"detail": f"acteur_id introuvables: {missing}"}, status=400)

        # Création de la ligne par acteur
        to_create = [
            MeteoAlertDecision(
                acteur_id_id=aid,
                alert_id_id=alert_id,
                meteo_status_action_id_id=action_id,
                comment=comment,
            )
            for aid in acteur_ids
        ]

        with transaction.atomic():
            created = MeteoAlertDecision.objects.bulk_create(to_create)

            MeteoAlert.objects.filter(**{alert_pk_field: alert_id}).update(statut=2)

        out = MeteoAlertDecisionSerializer(created, many=True).data
        return Response(
            {
                "created_count": len(created),
                "alert_id": alert_id,
                "alert_new_status": 2,
                "results": out
            },
            status=status.HTTP_201_CREATED
        )