"""
Author : franssen <franssen@mediabox.bi>
description : Viewset pour meteo_alert_decisions (CRUD simple)
date : 2026-02-17
"""
from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination, DynamicExpandMixin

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
        # Si meteo_status_action_id == 11, envoyer notifications aux acteurs décisionnaires de la zone
        instance = serializer.save()
        if instance.meteo_status_action_id and getattr(instance.meteo_status_action_id, 'id', None) == 11:
            zone_id = instance.acteur_id.zone_id_id if instance.acteur_id and instance.acteur_id.zone_id_id else None
            if zone_id:
                acteurs = MeteoActeur.objects.filter(zone_id_id=zone_id, is_active=True, role_id_id=1)
                for acteur in acteurs:
                    canal_id = getattr(acteur, 'canal_id_id', None)
                    langage_code = getattr(acteur, 'langage_code', 'FR')
                    MeteoNotifActeurDecision.objects.create(
                        alert_id=instance.alert_id_id,
                        zone_id=zone_id,
                        acteur_id=acteur.pk,
                        canal_id=canal_id or 0,
                        langage_code=langage_code or 'FR',
                        is_pilier=instance.is_pilier,
                    )
                # Envoi multi-canal selon canal_id de chaque acteur
                for acteur in acteurs:
                    canal_id = getattr(acteur, 'canal_id_id', None)
                    phone = getattr(acteur, 'telephone', None)
                    email = getattr(acteur, 'email', None)
                    txt_message = f"Décision enregistrée pour {getattr(instance.alert_id, 'label', '')}"
                    if canal_id == 1 and phone:
                        # SMS
                        send_sms_notification(phone, txt_message)
                    elif canal_id == 2 and phone:
                        # WhatsApp
                        # alert_sender = AlertSenderService()
                        # alert_sender.send_whatsapp(phone, txt_message)
                        return Response({'detail': 'Décision enregistrée et notification WhatsApp envoyée.'}, status=status.HTTP_201_CREATED)
                    elif canal_id == 3 and email:
                        # Email (à adapter selon votre logique d'envoi email)
                        # alert_sender.email_sender.send(email, txt_message)
                        pass
                    elif canal_id == 4:
                        # Radio (manuel ou log)
                        pass
                    elif canal_id == 5:
                        # TV (manuel ou log)
                        pass
            return Response({'detail': 'Décision enregistrée et notifications envoyées.'}, status=status.HTTP_201_CREATED)
        
        else:
            if instance.meteo_status_action_id and getattr(instance.meteo_status_action_id, 'id', None) == 2:
                # Mettre à jour le statut de l'alerte à 1
                alert = instance.alert_id
                if alert:
                    alert.statut = 1
                    alert.save(update_fields=['statut'])
                    # Mettre à jour le champ meteo_status_action_id à 3 pour tous les enregistrements ayant le même meteo_indicator_measure_id
                    meteo_indicator_measure_id = getattr(alert, 'meteo_indicator_measure_id', None)
                    if meteo_indicator_measure_id:
                        MeteoIndicatorMeasure.objects.filter(meteo_indicator_measure_id=meteo_indicator_measure_id).update(meteo_status_action_id=3)
        return Response({'detail': 'Décision enregistrée.'}, status=status.HTTP_201_CREATED)

