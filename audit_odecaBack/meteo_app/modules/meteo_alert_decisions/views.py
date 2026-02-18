"""
Author : franssen <franssen@mediabox.bi>
description : Viewset pour meteo_alert_decisions (CRUD simple)
date : 2026-02-17
"""
from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from rest_framework.decorators import action
from django.db.models import Q
from django.db import transaction
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import MeteoAlertDecision
from rest_framework.response import Response
from rest_framework import status
from .serializers import InsertMeteoAlertDecisionSerializer, MeteoAlertDecisionSerializer
from meteo_app.modules.meteo_acteur.models import MeteoActeur
from meteo_app.modules.meteo_notif_acteur_decision.models import MeteoNotifActeurDecision
from meteo_app.modules.meteo_indicator_measure.models import MeteoIndicatorMeasure
from notification_utils.notification_sender import send_sms_notification
import logging

LOGGER = logging.getLogger(__name__)

class MeteoAlertDecisionAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoAlertDecision.objects.all().order_by("-id")
    serializer_class_read = MeteoAlertDecisionSerializer
    serializer_class_write = InsertMeteoAlertDecisionSerializer

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = [
        "acteur_id",
        "user_id",
        "alert_id",
        "meteo_status_action_id",
        "created_at",
    ]

    permit_list_expands = [
        "acteur_id",
        "acteur_id.type_acteur_id",
        "acteur_id.province_id",
        "acteur_id.commune_id",
        "acteur_id.zone_id",
        "acteur_id.colline_id",
        "user_id",
        "user_id.profil_id",
        "user_id.fonction_id",
        "alert_id",
        "meteo_status_action_id",
    ]

    search_fields = [
        "comment",
        "acteur_id__nom",
        "acteur_id__email",
        "acteur_id__telephone",
        "acteur_id__organisation",
        "acteur_id__type_acteur_id__label",
        "acteur_id__province_id__PROVINCE_NAME",
        "acteur_id__commune_id__COMMUNE_NAME",
        "acteur_id__zone_id__ZONE_NAME",
        "acteur_id__colline_id__COLLINE_NAME",
        "user_id__nom",
        "user_id__prenom",
        "user_id__log_in",
        "user_id__telephone",
        "user_id__email_pro",
        "alert_id__code",
        "alert_id__label",
        "alert_id__description",
        "meteo_status_action_id__label",
    ]

    ordering_fields = ["id", "created_at"]
    ordering = ["-id"]

    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update"]:
            return self.serializer_class_write
        return self.serializer_class_read


    def perform_create(self, serializer):
        """
        Si meteo_status_action_id == 11: crée les notifications et envoie SMS après commit.
        Si meteo_status_action_id == 2: met à jour le statut de l'alerte.
        """
        instance = serializer.save()
        
        # Case 1: meteo_status_action_id == 11 → Créer notifications et envoyer SMS
        if instance.meteo_status_action_id and getattr(instance.meteo_status_action_id, 'id', None) == 11:
            zone_id = instance.acteur_id.zone_id_id if instance.acteur_id and instance.acteur_id.zone_id_id else None
            
            if zone_id:
                acteurs = MeteoActeur.objects.filter(zone_id_id=zone_id, is_active=True, role_id_id=1)
                
                # Créer les enregistrements MeteoNotifActeurDecision
                for acteur in acteurs:
                    canal_id = getattr(acteur, 'canal_id_id', None)
                    langage_code = getattr(acteur, 'langage_code', 'FR')
                    MeteoNotifActeurDecision.objects.create(
                        alert_id=instance.alert_id_id,
                        zone_id=zone_id,
                        acteur_id=acteur.pk,
                        canal_id=canal_id or 0,
                        comment=instance.comment,
                        langage_code=langage_code or 'FR',
                        is_pilier=instance.is_pilier,
                    )
                
                # Préparer les jobs d'envoi SMS (non-blocking)
                send_jobs = []
                for acteur in acteurs:
                    canal_id = getattr(acteur, 'canal_id_id', None)
                    phone = getattr(acteur, 'telephone', None)
                    email = getattr(acteur, 'email', None)
                    
                    txt_message = f"Décision enregistrée pour {getattr(instance.comment, 'upper', lambda: instance.comment)()} - Acteur: {acteur.nom} {acteur.prenom}"
                    
                    if canal_id == 1 and phone:
                        # SMS
                        normalized = "".join(c for c in str(phone) if c.isdigit() or c == "+").strip()
                        if len(normalized) >= 7:
                            send_jobs.append({
                                "canal": "sms",
                                "phone": normalized,
                                "message": txt_message,
                                "acteur_id": acteur.pk
                            })
                        else:
                            LOGGER.warning("Skipped SMS: invalid phone for acteur=%s phone=%s", acteur.pk, phone)
                    
                    elif canal_id == 2 and phone:
                        # WhatsApp (placeholder)
                        LOGGER.info("WhatsApp notification queued for acteur=%s", acteur.pk)
                    
                    elif canal_id == 3 and email:
                        # Email (placeholder)
                        LOGGER.info("Email notification queued for acteur=%s", acteur.pk)
                
                # Schedule SMS sending after DB commit
                if send_jobs:
                    def _send_notifications():
                        for job in send_jobs:
                            try:
                                result = send_sms_notification(job["phone"], job["message"])
                                if result.get("success"):
                                    LOGGER.info(
                                        "SMS SENT | acteur=%s phone=%s status=%s",
                                        job.get("acteur_id"), job.get("phone"), result.get("status_code")
                                    )
                                else:
                                    LOGGER.warning(
                                        "SMS FAILED | acteur=%s phone=%s status=%s error=%s",
                                        job.get("acteur_id"), job.get("phone"),
                                        result.get("status_code"), result.get("error")
                                    )
                            except Exception as exc:
                                LOGGER.exception("SMS EXCEPTION | acteur=%s phone=%s | exc=%s",
                                              job.get("acteur_id"), job.get("phone"), str(exc))
                    
                    transaction.on_commit(_send_notifications)
        
        # Case 2: meteo_status_action_id == 2 → Mettre à jour statut alerte
        elif instance.meteo_status_action_id and getattr(instance.meteo_status_action_id, 'id', None) == 2:
            alert = instance.alert_id
            if alert:
                alert.statut = 1
                alert.save(update_fields=['statut'])
                # Mettre à jour meteo_status_action_id = 3 pour enregistrements avec même meteo_indicator_measure_id
                meteo_indicator_measure_id = getattr(alert, 'meteo_indicator_measure_id', None)
                if meteo_indicator_measure_id:
                    MeteoIndicatorMeasure.objects.filter(meteo_indicator_measure_id=meteo_indicator_measure_id).update(meteo_status_action_id=3)
    
    @action(detail=False, methods=["get"], url_path="by-pilier")
    def by_pilier(self, request):
        """
        GET /meteo/meteo-alert-decisions/by-pilier/?is_pilier=1
        GET /meteo/meteo-alert-decisions/by-pilier/?is_pilier=1&alert_id=5

        - is_pilier: obligatoire (0,1,2) basé sur MeteoNotifActeurDecision.is_pilier
        - alert_id: optionnel (id de MeteoAlert)
        """
        
        is_pilier = request.query_params.get("is_pilier", None)
        alert_id = request.query_params.get("alert_id", None)

        if is_pilier is None:
            return Response(
                {"detail": "Paramètre 'is_pilier' obligatoire. Ex: ?is_pilier=1"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            is_pilier = int(is_pilier)
        except ValueError:
            return Response({"detail": "is_pilier doit être un entier."}, status=400)

        if is_pilier not in (0, 1, 2):
            return Response({"detail": "is_pilier doit être 0, 1 ou 2."}, status=400)

        # Récupérer les IDs des décisions liées via la table notif
        notif_qs = MeteoNotifActeurDecision.objects.filter(is_pilier=is_pilier)

        # alert_id optionnel (ici = MeteoAlertDecision.alert_id_id == MeteoAlert.id)
        if alert_id:
            try:
                alert_id_int = int(alert_id)
            except ValueError:
                return Response({"detail": "alert_id doit être un entier."}, status=400)
            notif_qs = notif_qs.filter(alert_id__alert_id_id=alert_id_int)

        decision_ids = notif_qs.values_list("alert_id_id", flat=True).distinct()

        # Filtrer les décisions
        qs = self.get_queryset().filter(id__in=decision_ids)

        # pagination + serializer normal (avec expand)
        page = self.paginate_queryset(qs)
        if page is not None:
            ser = self.get_serializer(page, many=True)
            return self.get_paginated_response(ser.data)

        ser = self.get_serializer(qs, many=True)
        return Response(ser.data)


