# views.py
from meteo_app.modules.meteo_indicator_measure.models import MeteoIndicatorMeasure
from meteo_app.modules.meteo_alert.models import MeteoAlert
from meteo_app.modules.meteo_diffusion_acteurs.models import MeteoDiffusionActeurs
from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoDiffusionAlert
from .serializers import MeteoDiffusionAlertSerializer, insertMeteoDiffusionAlertSerializers
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django.db import transaction

from django.conf import settings
from django.core.mail import send_mail


class MeteoDiffusionAlertAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoDiffusionAlert.objects.all().order_by("-date_created")
    serializer_class_read = MeteoDiffusionAlertSerializer
    serializer_class_write = insertMeteoDiffusionAlertSerializers

    filter_backends = [DjangoFilterBackend, SearchFilter]
    pagination_class = CustomPagination

    filterset_fields = [
        'alert_id',
        'canal_id',
        'user_id',
        'user_id__profil_id',
        'user_id__fonction_id',
        'cible_id',
        'cible_id__type_acteur_id',
    ]
    permit_list_expands = [
        'alert_id',
        'canal_id',
        'user_id',
        'user_id.profil_id',
        'user_id.fonction_id',
        'cible_id',
        'cible_id.type_acteur_id',
    ]
    search_fields = [
        'alert_id__code',
        'alert_id__label',
        'canal_id__canal_nom',
        'user_id__log_in',
        'user_id__password',
        'user_id__prenom',
        'user_id__telephone',
        'user_id__email_pro',
        'user_id__profil_id__profil_descr',
        'user_id__profil_id__code_societe',
        'user_id__fonction_id__description',
        'user_id__fonction_id__code_societe',
        'user_id__code_societe',
        'user_id__color',
        'cible_id__nom',
        'cible_id__prenom',
    ]

    @action(detail=False, methods=["post"])
    def diffuse_bulk(self, request):
        """
        Diffusion CAP basée sur :
        - zone_id (INT)
        - type_acteur_id (LISTE)
        - canal_id (LISTE)

        Body attendu:
        {
          "alert_id": 12,
          "indicator_measure_id": 1,
          "zone_id": 2,
          "type_acteur_id": [1,2,5],
          "message": "⚠️ Alerte Inondation – Kinindo...",
          "canal_id": [1,2,3],
          "user_id": 5
        }
        """

        data = request.data

        # 🔎 1. Validation minimale
        required_fields = [
            "alert_id",
            "indicator_measure_id",
            "zone_id",
            "type_acteur_id",
            "message",
            "canal_id"
        ]

        missing_fields = [f for f in required_fields if f not in data]
        if missing_fields:
            return Response(
                {"status": "error", "message": f"Champs manquants: {missing_fields}"},
                status=status.HTTP_400_BAD_REQUEST
            )

        alert_id = data.get("alert_id")
        indicator_measure_id = data.get("indicator_measure_id")
        zone_id = data.get("zone_id")
        type_acteur_ids = data.get("type_acteur_id")
        canal_ids = data.get("canal_id")
        message = data.get("message")
        user_id = data.get("user_id", None)

        # 🔐 Vérification des types
        if not isinstance(type_acteur_ids, list) or len(type_acteur_ids) == 0:
            return Response(
                {"status": "error", "message": "type_acteur_id doit être une liste non vide"},
                status=status.HTTP_400_BAD_REQUEST
            )

        if not isinstance(canal_ids, list) or len(canal_ids) == 0:
            return Response(
                {"status": "error", "message": "canal_id doit être une liste non vide"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # 🎯 2. Récupérer automatiquement les acteurs de la zone ciblée
        acteurs_qs = MeteoDiffusionActeurs.objects.filter(
            zone_id=zone_id,
            type_acteur_id__in=type_acteur_ids
        )

        if not acteurs_qs.exists():
            return Response(
                {
                    "status": "error",
                    "message": "Aucun acteur actif trouvé pour cette zone et ces types d'acteurs"
                },
                status=status.HTTP_404_NOT_FOUND
            )

        # 📡 3. Construire les lignes de diffusion (acteur × canal)
        rows_to_create = []
        acteurs_ids = list(acteurs_qs.values_list("acteur_id", flat=True))

        for acteur_id in acteurs_ids:
            for canal_id in canal_ids:
                rows_to_create.append(
                    MeteoDiffusionAlert(
                        alert_id_id=alert_id,
                        cible_id_id=acteur_id,
                        message=message,
                        canal_id_id=canal_id,
                        statut=1,          # 1 = en attente (logique diffusion)
                        user_id_id=user_id
                    )
                )

        # ✉️ Préparer envoi emails (si canal mail=3)
        EMAIL_CANAL_ID = 3
        email_requested = EMAIL_CANAL_ID in canal_ids

        # destinataires = emails des acteurs sélectionnés
        recipients = list(
            acteurs_qs.exclude(email__isnull=True).exclude(email="").values_list("email", flat=True)
        )
        # nettoyage + dédoublonnage
        recipients = list(dict.fromkeys([str(e).strip() for e in recipients if e and str(e).strip()]))

        emails_sent = 0
        emails_skipped_no_email = max(0, len(acteurs_ids) - len(recipients))

        try:
            with transaction.atomic():
                # 🚀 4. Insert massif
                MeteoDiffusionAlert.objects.bulk_create(rows_to_create, batch_size=1000)

                # 🚨 5. Update statut de l'alerte (diffusée = 3)
                updated_alert = MeteoAlert.objects.filter(id=alert_id).update(statut=3)
                if updated_alert == 0:
                    raise Exception("alert_id introuvable dans meteo_alert")

                # 📊 6. Marquer l'indicateur comme diffusé
                updated_measure = MeteoIndicatorMeasure.objects.filter(
                    id=indicator_measure_id
                ).update(est_diffuse=1)

                if updated_measure == 0:
                    raise Exception("indicator_measure_id introuvable dans meteo_indicator_measure")

                # ✉️ 7. Envoi email APRÈS COMMIT (important)
                if email_requested and recipients:
                    subject = f"⚠️ Alerte météo #{alert_id}"
                    from_email = getattr(settings, "DEFAULT_FROM_EMAIL", None) or None

                    def _send_emails_one_by_one():
                        nonlocal emails_sent
                        count = 0
                        for r in recipients:
                            # 1 mail par destinataire => confidentialité
                            send_mail(
                                subject=subject,
                                message=message,
                                from_email=from_email,
                                recipient_list=[r],
                                fail_silently=False
                            )
                            count += 1
                        emails_sent = count

                    transaction.on_commit(_send_emails_one_by_one)

        except Exception as e:
            return Response(
                {"status": "error", "message": f"Erreur lors de la diffusion: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

        return Response(
            {
                "status": "success",
                "message": "Diffusion CAP exécutée avec succès",
                "zone_id": zone_id,
                "types_acteurs_cibles": type_acteur_ids,
                "nombre_acteurs_notifies": len(acteurs_ids),
                "canaux_utilises": canal_ids,
                "lignes_diffusion_creees": len(rows_to_create),
                "alert_statut": 3,
                "indicator_est_diffuse": 1,

                # email stats
                "email_requested": email_requested,
                "email_recipients": len(recipients),
                "emails_skipped_no_email": emails_skipped_no_email,
                "emails_sent": emails_sent,
                "email_canal_id": EMAIL_CANAL_ID,
            },
            status=status.HTTP_201_CREATED
        )
