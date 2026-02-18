"""
Author: Franssen <franssen@mediabox.bi>
Description: CRUD + bulk-sms for meteo_notif_diffusion
Date: 2026-02-18
"""

import logging
from django.db import transaction
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
from .models import MeteoNotifDiffusion
from notification_utils.notification_sender import send_sms_notification


@api_view(["POST"])
@permission_classes([AllowAny])
def send_meteo_sms_to_diffusion_list(request):
        message = request.data.get("message")
        if not message or not str(message).strip():
            return Response(
                {"success": False, "error": "Le champ 'message' est requis."},
                status=status.HTTP_400_BAD_REQUEST
            )

        telephones = (
            MeteoNotifDiffusion.objects
            .exclude(telephone__isnull=True)
            .exclude(telephone__exact="")
            .values_list("telephone", flat=True)
        )

        if not telephones:
            return Response(
                {"success": False, "error": "Aucun numéro trouvé dans meteo_notif_diffusion."},
                status=status.HTTP_404_NOT_FOUND
            )

        results = []
        sent = 0
        failed = 0

        for phone in telephones:
            r = send_sms_notification(phone=phone, txt_message=message)
            results.append({"phone": phone, **r})
            if r.get("success"):
                sent += 1
            else:
                failed += 1

        return Response(
            {
                "success": True,
                "message": "Traitement terminé.",
                "total": len(results),
                "sent": sent,
                "failed": failed,
                "details": results,
            },
            status=status.HTTP_200_OK
        )

