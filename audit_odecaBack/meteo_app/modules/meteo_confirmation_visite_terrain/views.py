"""
Author : franssen <franssen@mediabox.bi>
description : CRUD + bulk-create for MeteoFieldRequest
date : 2026-02-17
"""
from rest_framework import viewsets
from cafe_app.utils import CustomPagination
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django.db import transaction
import logging
from .models import MeteoFieldRequest
from .serializers import MeteoFieldRequestSerializer, InsertMeteoFieldRequestSerializer,BulkMeteoFieldRequestSerializer


from meteo_app.modules.meteo_acteur.models import MeteoActeur
from meteo_app.modules.meteo_indicator_measure.models import MeteoIndicatorMeasure
from localisation_app.modules.zones.models import syst_zones

from meteo_app.modules.meteo_notif_acteur_decision.models import MeteoNotifActeurDecision
from notification_utils.notification_sender import send_sms_notification

LOGGER = logging.getLogger(__name__)


class MeteoFieldRequestAPIView(viewsets.ModelViewSet):
    queryset = MeteoFieldRequest.objects.all().order_by("-id")
    serializer_class_read = MeteoFieldRequestSerializer
    serializer_class_write = InsertMeteoFieldRequestSerializer

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = ["actor_id", "meteo_indicator_measure_id", "zone_id", "created_at", "pilier"]
    search_fields = ["message"]
    ordering_fields = ["id", "created_at", "pilier"]
    ordering = ["-id"]

    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update"]:
            return self.serializer_class_write
        return self.serializer_class_read


    
    # @action(detail=False, methods=["post"], url_path="bulk-create")
    # def bulk_create(self, request):
    #     payload = BulkMeteoFieldRequestSerializer(data=request.data)
    #     payload.is_valid(raise_exception=True)
    #     data = payload.validated_data

    #     actor_ids = data["actor_ids"]
    #     measure_id = data["meteo_indicator_measure_id"]
    #     formats = data.get("formats", [])
    #     message = data["message"]
    #     pilier = data.get("pilier", 0)

    #     to_create = [
    #         MeteoFieldRequest(
    #             actor_id=aid,
    #             meteo_indicator_measure_id=measure_id,
    #             # zone_id retiré
    #             formats=formats,
    #             message=message,
    #             pilier=pilier
    #         )
    #         for aid in actor_ids
    #     ]

    #     notifications_summary = {
    #         "notif_decision_created": 0,
    #         "sms_attempts": 0,
    #         "whatsapp_to_send": 0,
    #         "email_to_send": 0,
    #     }
    #     send_jobs = []

    #     with transaction.atomic():
    #         created = MeteoFieldRequest.objects.bulk_create(to_create)

    #         notifs_acteurs = MeteoActeur.objects.filter(
    #             acteur_id__in=actor_ids,
    #             is_active=True,
    #             role_id_id=1
    #         )

    #         # Préparer envois
    #         for acteur in notifs_acteurs:
    #             canal_id = getattr(acteur, "canal_id_id", None)
    #             phone = getattr(acteur, "telephone", None)
    #             email = getattr(acteur, "email", None)

    #             txt_message = f"Décision enregistrée pour {message.upper()} - Acteur: {acteur.nom} {acteur.prenom}"

    #             if canal_id == 1 and phone:
    #                 normalized = "".join([c for c in str(phone) if c.isdigit() or c == "+"]).strip()
    #                 if len(normalized) >= 7:
    #                     send_jobs.append({
    #                         "canal": "sms",
    #                         "phone": normalized,
    #                         "message": txt_message,
    #                         "acteur_id": acteur.pk
    #                     })
    #                     notifications_summary["sms_attempts"] += 1
    #                 else:
    #                     LOGGER.warning("Skipped SMS: invalid phone acteur=%s phone=%s", acteur.pk, phone)

    #             elif canal_id == 2 and phone:
    #                 notifications_summary["whatsapp_to_send"] += 1

    #             elif canal_id == 3 and email:
    #                 notifications_summary["email_to_send"] += 1

    #         if send_jobs:
    #             def _process_send_jobs(jobs=send_jobs):
    #                 for job in jobs:
    #                     try:
    #                         if job["canal"] == "sms":
    #                             res = send_sms_notification(job["phone"], job["message"])
    #                             LOGGER.info(
    #                                 "SMS send result acteur=%s phone=%s res=%s",
    #                                 job.get("acteur_id"), job.get("phone"), res
    #                             )
    #                     except Exception:
    #                         LOGGER.exception("Error sending notification job=%s", job)

    #             transaction.on_commit(_process_send_jobs)

    #     out = MeteoFieldRequestSerializer(created, many=True).data
    #     return Response(
    #         {
    #             "created_count": len(created),
    #             "results": out,
    #             "notifications": notifications_summary,
    #             "detail": "Demandes créées et notifications envoyées aux acteurs ciblés."
    #         },
    #         status=status.HTTP_201_CREATED
        # )

    @action(detail=False, methods=["post"], url_path="bulk-create")
    def bulk_create(self, request):
        payload = BulkMeteoFieldRequestSerializer(data=request.data)
        payload.is_valid(raise_exception=True)
        data = payload.validated_data

        actor_ids = data["actor_ids"]
        measure_id = data["meteo_indicator_measure_id"]
        formats = data.get("formats", [])
        message = data["message"]
        pilier = data.get("pilier", 0)

        to_create = [
            MeteoFieldRequest(
                actor_id=aid,
                meteo_indicator_measure_id=measure_id,
                zone_id=None,
                formats=formats,
                message=message,
                pilier=pilier
            )
            for aid in actor_ids
        ]

        notifications_summary = {
            "sms_attempts": 0,
            "sms_sent": 0,
            "sms_failed": 0,
            "whatsapp_to_send": 0,
            "email_to_send": 0,
        }
        send_jobs = []

        with transaction.atomic():
            created = MeteoFieldRequest.objects.bulk_create(to_create)

            notifs_acteurs = MeteoActeur.objects.filter(
                acteur_id__in=actor_ids,
                is_active=True,
                role_id_id=1
            )

            for acteur in notifs_acteurs:
                canal_id = getattr(acteur, "canal_id_id", None)
                phone = getattr(acteur, "telephone", None)
                email = getattr(acteur, "email", None)

                txt_message = f"Demande terrain: {message}".strip()

                if canal_id == 1 and phone:
                    normalized = "".join(c for c in str(phone) if c.isdigit() or c == "+").strip()
                    if len(normalized) >= 7:
                        send_jobs.append({
                            "canal": "sms",
                            "phone": normalized,
                            "message": txt_message,
                            "acteur_id": acteur.acteur_id
                        })
                        notifications_summary["sms_attempts"] += 1
                    else:
                        LOGGER.warning("Skipped SMS invalid phone acteur=%s phone=%s", acteur.acteur_id, phone)

                elif canal_id == 2 and phone:
                    notifications_summary["whatsapp_to_send"] += 1

                elif canal_id == 3 and email:
                    notifications_summary["email_to_send"] += 1

            def _send_all_sms():
                nonlocal notifications_summary
                for job in send_jobs:
                    try:
                        result = send_sms_notification(job["phone"], job["message"])
                        success = result.get("success", False)

                        if success:
                            notifications_summary["sms_sent"] += 1
                            LOGGER.info(
                                "SMS SENT | acteur=%s phone=%s status=%s",
                                job.get("acteur_id"), job.get("phone"), result.get("status_code")
                            )
                        else:
                            notifications_summary["sms_failed"] += 1
                            LOGGER.warning(
                                "SMS FAILED | acteur=%s phone=%s status=%s error=%s",
                                job.get("acteur_id"), job.get("phone"), 
                                result.get("status_code"), result.get("error")
                            )
                    except Exception as exc:
                        notifications_summary["sms_failed"] += 1
                        LOGGER.exception("SMS EXCEPTION | acteur=%s phone=%s | exc=%s", 
                                       job.get("acteur_id"), job.get("phone"), str(exc))

            transaction.on_commit(_send_all_sms)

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

        qs = self.get_queryset().filter(meteo_indicator_measure_id=measure_id)
        page = self.paginate_queryset(qs)
        if page is not None:
            # Passer le contexte de la requête pour supporter l'expand
            ser = self.get_serializer(page, many=True, context={'request': request})
            return self.get_paginated_response(ser.data)

        # Passer le contexte de la requête pour supporter l'expand
        ser = self.get_serializer(qs, many=True, context={'request': request})
        return Response(ser.data, status=status.HTTP_200_OK)