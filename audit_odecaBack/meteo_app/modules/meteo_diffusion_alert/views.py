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
        Body attendu:
        {
          "alert_id": 12,
          "indicator_measure_id": 1,
          "zone_id": 2,
          "type_acteur_id": [1,2,5],
          "message": "⚠️ Alerte ...",
          "canal_id": [1,2,3],
          "user_id": 5
        }
        """
        data = request.data

        # =========================
        # 1) Validation / normalisation
        # =========================
        required_fields = ["alert_id", "indicator_measure_id", "zone_id", "type_acteur_id", "message", "canal_id"]
        missing_fields = [f for f in required_fields if f not in data]
        if missing_fields:
            return Response(
                {"status": "error", "message": f"Champs manquants: {missing_fields}"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # cast ints
        try:
            alert_id = int(data.get("alert_id"))
            indicator_measure_id = int(data.get("indicator_measure_id"))
            zone_id = int(data.get("zone_id"))
        except Exception:
            return Response(
                {"status": "error", "message": "alert_id, indicator_measure_id, zone_id doivent être des entiers"},
                status=status.HTTP_400_BAD_REQUEST
            )

        message = (data.get("message") or "").strip()
        if not message:
            return Response(
                {"status": "error", "message": "message ne peut pas être vide"},
                status=status.HTTP_400_BAD_REQUEST
            )

        type_acteur_ids = data.get("type_acteur_id")
        canal_ids = data.get("canal_id")
        user_id = data.get("user_id", None)

        if user_id is not None:
            try:
                user_id = int(user_id)
            except Exception:
                return Response(
                    {"status": "error", "message": "user_id doit être un entier ou null"},
                    status=status.HTTP_400_BAD_REQUEST
                )

        if not isinstance(type_acteur_ids, list) or not type_acteur_ids:
            return Response(
                {"status": "error", "message": "type_acteur_id doit être une liste non vide"},
                status=status.HTTP_400_BAD_REQUEST
            )
        if not isinstance(canal_ids, list) or not canal_ids:
            return Response(
                {"status": "error", "message": "canal_id doit être une liste non vide"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # nettoyer + convertir en int (dédupliquer)
        try:
            type_acteur_ids = sorted({int(x) for x in type_acteur_ids})
            canal_ids = sorted({int(x) for x in canal_ids})
        except Exception:
            return Response(
                {"status": "error", "message": "type_acteur_id et canal_id doivent contenir des entiers"},
                status=status.HTTP_400_BAD_REQUEST
            )

        EMAIL_CANAL_ID = 3
        email_requested = EMAIL_CANAL_ID in canal_ids

        # =========================
        # 2) Vérifier existence alerte + indicator (early fail)
        # =========================
        alert_pk = MeteoAlert._meta.pk.name
        if not MeteoAlert.objects.filter(**{alert_pk: alert_id}).exists():
            return Response(
                {"status": "error", "message": f"Alerte introuvable: {alert_id}"},
                status=status.HTTP_404_NOT_FOUND
            )

        measure_pk = MeteoIndicatorMeasure._meta.pk.name
        if not MeteoIndicatorMeasure.objects.filter(**{measure_pk: indicator_measure_id}).exists():
            return Response(
                {"status": "error", "message": f"Indicator measure introuvable: {indicator_measure_id}"},
                status=status.HTTP_404_NOT_FOUND
            )

        # =========================
        # 3) Récupérer acteurs ciblés
        # =========================
        acteurs_qs = MeteoDiffusionActeurs.objects.filter(
            zone_id=zone_id,
            type_acteur_id__in=type_acteur_ids
        )

        if not acteurs_qs.exists():
            return Response(
                {"status": "error", "message": "Aucun acteur trouvé pour cette zone et ces types"},
                status=status.HTTP_404_NOT_FOUND
            )

        acteurs_ids = list(acteurs_qs.values_list("acteur_id", flat=True))
        nb_acteurs = len(acteurs_ids)

        # emails (si demandé)
        recipients = []
        if email_requested:
            recipients = list(
                acteurs_qs.exclude(email__isnull=True).exclude(email="").values_list("email", flat=True)
            )
            recipients = list(dict.fromkeys([str(e).strip() for e in recipients if e and str(e).strip()]))

        # =========================
        # 4) Construire rows diffusion (sans doublons)
        # =========================
        # Option: éviter de recréer si déjà existant (sans contrainte unique)
        existing_pairs = set()
        existing_qs = MeteoDiffusionAlert.objects.filter(
            alert_id_id=alert_id,
            cible_id_id__in=acteurs_ids,
            canal_id_id__in=canal_ids
        ).values_list("cible_id_id", "canal_id_id")

        for a_id, c_id in existing_qs:
            existing_pairs.add((int(a_id), int(c_id)))

        rows_to_create = []
        for acteur_id in acteurs_ids:
            for canal_id in canal_ids:
                if (int(acteur_id), int(canal_id)) in existing_pairs:
                    continue
                rows_to_create.append(
                    MeteoDiffusionAlert(
                        alert_id_id=alert_id,
                        cible_id_id=acteur_id,
                        message=message,
                        canal_id_id=canal_id,
                        statut=1,          # 1 = en attente
                        user_id_id=user_id
                    )
                )

        # =========================
        # 5) Transaction DB + email after commit
        # =========================
        emails_sent = 0
        email_errors = {}

        try:
            with transaction.atomic():
                created = 0
                if rows_to_create:
                    MeteoDiffusionAlert.objects.bulk_create(rows_to_create, batch_size=1000)
                    created = len(rows_to_create)

                # alerte => statut diffusé = 3
                updated_alert = MeteoAlert.objects.filter(**{alert_pk: alert_id}).update(statut=3)
                if updated_alert == 0:
                    raise Exception(f"Alerte introuvable pendant update (pk={alert_pk}, value={alert_id})")

                # indicator => est_diffuse = 1
                updated_measure = MeteoIndicatorMeasure.objects.filter(**{measure_pk: indicator_measure_id}).update(est_diffuse=1)
                if updated_measure == 0:
                    raise Exception(f"Indicator measure introuvable pendant update (pk={measure_pk}, value={indicator_measure_id})")

                # Email: après commit
                if email_requested and recipients:
                    from_email = getattr(settings, "EMAIL_HOST_USER", None)
                    if not from_email:
                        raise Exception("EMAIL_HOST_USER est vide (env non chargé)")

                    subject = f"⚠️ Alerte météo #{alert_id}"

                    def _send_emails():
                        nonlocal emails_sent
                        for r in recipients:
                            try:
                                send_mail(
                                    subject=subject,
                                    message=message,
                                    from_email=from_email,
                                    recipient_list=[r],   # confidentialité
                                    fail_silently=False
                                )
                                emails_sent += 1
                            except Exception as ex:
                                email_errors[r] = str(ex)

                        if email_errors:
                            # log serveur
                            print("EMAIL ERRORS:", email_errors)

                    transaction.on_commit(_send_emails)

        except Exception as e:
            return Response(
                {"status": "error", "message": f"Erreur lors de la diffusion: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

        return Response(
            {
                "status": "success",
                "message": "Diffusion CAP exécutée",
                "alert_id": alert_id,
                "zone_id": zone_id,
                "types_acteurs_cibles": type_acteur_ids,
                "canaux_utilises": canal_ids,

                "acteurs_trouves": nb_acteurs,
                "lignes_deja_existantes": len(existing_pairs),
                "lignes_creees": len(rows_to_create),

                "alert_statut": 3,
                "indicator_est_diffuse": 1,

                "email_requested": email_requested,
                "email_recipients": len(recipients),
                "emails_sent": emails_sent,
                "email_errors_count": len(email_errors),
            },
            status=status.HTTP_201_CREATED
        )
