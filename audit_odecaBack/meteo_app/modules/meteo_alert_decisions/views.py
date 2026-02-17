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
from meteo_app.modules.meteo_indicator_measure.models import MeteoIndicatorMeasure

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
        payload_ser = BulkMeteoAlertDecisionSerializer(data=request.data)
        payload_ser.is_valid(raise_exception=True)
        data = payload_ser.validated_data

        alert_id = data["alert_id"]
        action_id = data["meteo_status_action_id"]
        comment = data["comment"]
        user_id = data.get("user_id", None)
        acteur_ids = data.get("acteur_id", [])

        alert_pk_field = MeteoAlert._meta.pk.name

        if not MeteoAlert.objects.filter(**{alert_pk_field: alert_id}).exists():
            return Response({"detail": f"alert_id={alert_id} introuvable."}, status=400)

        if not MeteoStatusAction.objects.filter(id=action_id).exists():
            return Response({"detail": f"meteo_status_action_id={action_id} introuvable."}, status=400)

        to_create = []

        if action_id == 4:
            # valider acteurs
            existing_acteurs = set(
                MeteoActeur.objects.filter(acteur_id__in=acteur_ids).values_list("acteur_id", flat=True)
            )
            missing = [aid for aid in acteur_ids if aid not in existing_acteurs]
            if missing:
                return Response({"detail": f"acteur_id introuvables: {missing}"}, status=400)

            for aid in acteur_ids:
                to_create.append(MeteoAlertDecision(
                    acteur_id_id=aid,
                    user_id_id=None,
                    alert_id_id=alert_id,
                    meteo_status_action_id_id=action_id,
                    comment=comment,
                ))
        else:
            # ici décision par user
            to_create.append(MeteoAlertDecision(
                acteur_id_id=None,
                user_id_id=user_id,
                alert_id_id=alert_id,
                meteo_status_action_id_id=action_id,
                comment=comment,
            ))

            
# si envoyer dans le body meteo_status_action_id == 2 mettre ajour statut a 1 dans MeteoAlert
# si envoyer dans le body meteo_status_action_id == 4 on ne met pas a jour le statut = 1 dans MeteoAlert
# si c'est valiser meteo_status_action_id =3

        with transaction.atomic():
            created = MeteoAlertDecision.objects.bulk_create(to_create)
            if action_id == 2:
                MeteoAlert.objects.filter(**{alert_pk_field: alert_id}).update(statut=1)
                MeteoIndicatorMeasure.objects.filter(id=MeteoAlert.objects.get(**{alert_pk_field: alert_id}).meteo_indicator_measure_id).update(meteo_status_action_id=3)
            if action_id == 4:
                MeteoAlert.objects.filter(**{alert_pk_field: alert_id}).update(statut=0)

        out = MeteoAlertDecisionSerializer(created, many=True).data
        return Response(
            {"created_count": len(created), "alert_id": alert_id, "alert_new_status": 2, "results": out},
            status=status.HTTP_201_CREATED
        )