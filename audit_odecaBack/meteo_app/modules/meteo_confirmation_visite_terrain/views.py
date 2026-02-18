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
import logging

from .models import MeteoFieldRequest
from .serializers import (
    MeteoFieldRequestSerializer,
    InsertMeteoFieldRequestSerializer,
    BulkMeteoFieldRequestSerializer
)

from meteo_app.modules.meteo_acteur.models import MeteoActeur
from meteo_app.modules.meteo_indicator_measure.models import MeteoIndicatorMeasure
from localisation_app.modules.zones.models import syst_zones

from meteo_app.modules.meteo_notif_acteur_decision.models import MeteoNotifActeurDecision
from notification_utils.notification_sender import send_sms_notification

LOGGER = logging.getLogger(__name__)


class MeteoFieldRequestAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoFieldRequest.objects.all().order_by("-id")
    serializer_class_read = MeteoFieldRequestSerializer
    serializer_class_write = InsertMeteoFieldRequestSerializer

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = ["actor_id", "meteo_indicator_measure_id", "zone_id", "created_at", "pilier"]
    search_fields = ["message"]
    ordering_fields = ["id", "created_at", "pilier"]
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
          "actor_ids": [2,5,9],
          "meteo_indicator_measure_id": 65,
          "zone_id": 133,
          "formats": ["VIDEO","AUDIO","PHOTO","DRONE"],
          "message": "...",
          "pilier": 1
        }
        """
        payload = BulkMeteoFieldRequestSerializer(data=request.data)
        payload.is_valid(raise_exception=True)
        data = payload.validated_data

        actor_ids = data["actor_ids"]  # ids métier (acteur_id)
        measure_id = data["meteo_indicator_measure_id"]
        zone_id = data["zone_id"]
        formats = data.get("formats", [])
        message = data["message"]
        pilier = data.get("pilier", 0)

        # --- validate & fetch measure instance ---
        try:
            measure = MeteoIndicatorMeasure.objects.get(id=measure_id)
        except MeteoIndicatorMeasure.DoesNotExist:
            return Response(
                {"detail": f"meteo_indicator_measure_id={measure_id} introuvable."},
                status=status.HTTP_400_BAD_REQUEST
            )

        # --- validate & fetch zone instance (pk peut ne pas être 'id') ---
        zone_pk = syst_zones._meta.pk.name
        try:
            zone_obj = syst_zones.objects.get(**{zone_pk: zone_id})
        except syst_zones.DoesNotExist:
            return Response(
                {"detail": f"zone_id={zone_id} introuvable."},
                status=status.HTTP_400_BAD_REQUEST
            )

        # --- fetch acteurs par acteur_id (id métier) ---
        acteurs_map = {
            a.acteur_id: a
            for a in MeteoActeur.objects.filter(acteur_id__in=actor_ids)
        }
        missing = [aid for aid in actor_ids if aid not in acteurs_map]
        if missing:
            return Response(
                {"detail": f"actor_ids introuvables: {missing}"},
                status=status.HTTP_400_BAD_REQUEST
            )

        to_create = [
            MeteoFieldRequest(
                actor_id=acteurs_map[aid],
                meteo_indicator_measure_id=measure,        
                zone_id=zone_obj,                          
                formats=formats,
                message=message,
                pilier=pilier
            )
            for aid in actor_ids
        ]

        notifications_summary = {
            "notif_decision_created": 0,
            "sms_attempts": 0,
            "whatsapp_to_send": 0,
            "email_to_send": 0,
        }
        send_jobs = []

        with transaction.atomic():
            created = MeteoFieldRequest.objects.bulk_create(to_create)

            # Acteurs à notifier (role pilier = 1) dans la zone du body
            notifs_acteurs = MeteoActeur.objects.filter(zone_id_id=zone_id, is_active=True, role_id_id=1)

            # 1) Création des lignes de décision (si tu veux vraiment créer)
            for acteur in notifs_acteurs:
                canal_id = getattr(acteur, "canal_id_id", None)
                langage_code = getattr(acteur, "langage_code", "FR")

                MeteoNotifActeurDecision.objects.create(
                    zone_id=zone_id,
                    acteur_id=acteur.pk,
                    canal_id=canal_id or 0,
                    comment=message,
                    langage_code=langage_code or "FR",
                    is_pilier=pilier,
                )
                notifications_summary["notif_decision_created"] += 1

            # Préparer envois
            for acteur in notifs_acteurs:
                canal_id = getattr(acteur, "canal_id_id", None)
                phone = getattr(acteur, "telephone", None)
                email = getattr(acteur, "email", None)

                txt_message = f"Décision enregistrée pour {message.upper()} - Acteur: {acteur.nom} {acteur.prenom}"

                if canal_id == 1 and phone:
                    normalized = "".join([c for c in str(phone) if c.isdigit() or c == "+"]).strip()
                    if len(normalized) >= 7:
                        send_jobs.append({
                            "canal": "sms",
                            "phone": normalized,
                            "message": txt_message,
                            "acteur_id": acteur.pk
                        })
                        notifications_summary["sms_attempts"] += 1
                    else:
                        LOGGER.warning("Skipped SMS: invalid phone acteur=%s phone=%s", acteur.pk, phone)

                elif canal_id == 2 and phone:
                    notifications_summary["whatsapp_to_send"] += 1

                elif canal_id == 3 and email:
                    notifications_summary["email_to_send"] += 1

            # Envoi après commit
            if send_jobs:
                def _process_send_jobs(jobs=send_jobs):
                    for job in jobs:
                        try:
                            if job["canal"] == "sms":
                                res = send_sms_notification(job["phone"], job["message"])
                                LOGGER.info("SMS send result acteur=%s phone=%s res=%s",
                                            job.get("acteur_id"), job.get("phone"), res)
                        except Exception:
                            LOGGER.exception("Error sending notification job=%s", job)

                transaction.on_commit(_process_send_jobs)

        out = MeteoFieldRequestSerializer(created, many=True).data
        return Response(
            {
                "created_count": len(created),
                "results": out,
                "notifications": notifications_summary,
                "detail": "Demandes créées et notifications traitées."
            },
            status=status.HTTP_201_CREATED
        )

    @action(detail=False, methods=["get"], url_path="by-measure")
    def by_measure(self, request):
        measure_id = request.query_params.get("meteo_indicator_measure_id")
        if not measure_id:
            return Response({"detail": "Paramètre 'meteo_indicator_measure_id' obligatoire"}, status=400)
        try:
            measure_id = int(measure_id)
        except ValueError:
            return Response({"detail": "meteo_indicator_measure_id doit être un entier."}, status=400)

        qs = self.get_queryset().filter(meteo_indicator_measure_id_id=measure_id)
        page = self.paginate_queryset(qs)
        if page is not None:
            ser = self.get_serializer(page, many=True)
            return self.get_paginated_response(ser.data)

        ser = self.get_serializer(qs, many=True)
        return Response(ser.data, status=status.HTTP_200_OK)