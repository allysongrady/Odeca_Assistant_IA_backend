# views.py
import json as pyjson

from django.db import transaction
from django.utils import timezone

from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Q
from meteo_app.modules.ews_odk_confirmation_terrain.models import OdkConfirmationJson
from .models import OdkConfirmationTerrainTraite
from .serializers import OdkConfirmationTerrainTraiteSerializer

def _to_int(v):
    if v is None:
        return None
    try:
        if isinstance(v, bool):
            return int(v)
        if isinstance(v, (int, float)):
            return int(v)
        s = str(v).strip()
        if s == "":
            return None
        return int(float(s))
    except Exception:
        return None


def _parse_geopoint(value):
    """
    Kobo geopoint: "lat lon alt acc"
    On ne garde que (lat, lon).
    """
    if not value:
        return (None, None)

    if isinstance(value, (list, tuple)) and len(value) >= 2:
        try:
            return (float(value[0]), float(value[1]))
        except Exception:
            return (None, None)

    if isinstance(value, str):
        parts = value.strip().split()
        if len(parts) >= 2:
            try:
                return (float(parts[0]), float(parts[1]))
            except Exception:
                return (None, None)

    return (None, None)


class OdkConfirmationTerrainTraiteViewSet(viewsets.ModelViewSet):
    """
    CRUD sur les données propres + endpoint de traitement automatique.
    """
    queryset = OdkConfirmationTerrainTraite.objects.all().order_by("-date_insertion")
    serializer_class = OdkConfirmationTerrainTraiteSerializer

    # =========================================================
    # TRAITEMENT AUTO : OdkConfirmationJson (raw) -> Traite (clean)
    # =========================================================
    @action(detail=False, methods=["get"], url_path="process_raw_confirmation_auto")
    def process_raw_confirmation_auto(self, request):
        """
        GET /odk_confirmation_terrain_traite/process_raw_confirmation_auto/

        - prend les N premiers OdkConfirmationJson où traiter=0 et json non null
        - parse le JSON
        - extrait les champs du formulaire:
            code_declaration, constat, matricule, point, image, observations, deviceid
        - insère dans OdkConfirmationTerrainTraite (id_json = raw)
        - met raw.traiter=1 UNIQUEMENT si insertion OK
        """
        LIMIT = 50

        raws = OdkConfirmationJson.objects.filter(
            traiter=0,
            json__isnull=False
        ).order_by("date_insertion")[:LIMIT]

        if not raws:
            return Response(
                {"message": "Aucune confirmation terrain brute à traiter", "processed": 0},
                status=status.HTTP_200_OK
            )

        processed = 0
        failed = 0
        details = []

        for raw in raws:
            try:
                # 1) Charger payload
                payload = raw.json
                if isinstance(payload, str):
                    payload = pyjson.loads(payload)

                if not isinstance(payload, dict):
                    raise ValueError("Le champ json n'est pas un objet JSON (dict)")

                # 2) Extraire champs Kobo (selon ton XLSX)
                code_declaration = (payload.get("code_declaration") or "").strip()
                constat = _to_int(payload.get("constat"))  # 1=Confirmer, 2=Rejeter
                matricule = (payload.get("matricule") or "").strip()

                lat, lon = _parse_geopoint(payload.get("point"))

                image = payload.get("image")  # peut être null/absent
                observations = (payload.get("observations") or "").strip()

                deviceid = payload.get("deviceid") or payload.get("DeviceID") or None

                # 3) Valider minimum côté backend (avant serializer)
                if not code_declaration:
                    raise ValueError("code_declaration vide")
                if constat is None:
                    raise ValueError("constat manquant ou invalide")
                if not matricule:
                    raise ValueError("matricule vide")
                if not observations:
                    raise ValueError("observations vide")

                data_clean = {
                    "id_json": raw.id,  # FK via PK (DRF accepte l'id)
                    "code_declaration": code_declaration,
                    "constat": constat,
                    "matricule": matricule,
                    "latitude": lat,
                    "longitude": lon,
                    "image": image,
                    "observations": observations,
                    "deviceid": deviceid,
                }

                serializer = OdkConfirmationTerrainTraiteSerializer(data=data_clean)
                serializer.is_valid(raise_exception=True)

                # 4) Sauver en transaction + marquer raw traité seulement si OK
                with transaction.atomic():
                    obj = serializer.save()
                    raw.traiter = 1
                    raw.save(update_fields=["traiter"])

                processed += 1
                details.append({
                    "raw_id": raw.id,
                    "traite_id": obj.id,
                    "code_declaration": code_declaration,
                    "status": "ok",
                })

            except Exception as e:
                failed += 1
                details.append({
                    "raw_id": getattr(raw, "id", None),
                    "status": "error",
                    "error": str(e),
                })

        return Response(
            {
                "message": "Traitement automatique confirmation terrain terminé",
                "limit": LIMIT,
                "processed": processed,
                "failed": failed,
                "details": details,
            },
            status=status.HTTP_200_OK
        )
