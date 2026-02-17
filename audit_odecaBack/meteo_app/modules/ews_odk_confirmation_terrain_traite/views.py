# meteo_app/modules/ews_odk_confirmation_terrain_traite/views.py
import json as pyjson

from django.db import transaction
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status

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


def _get_path(payload: dict, path: str, default=None):
    """
    Supporte 2 formats Kobo :
    1) Clé plate avec slash: "confirmation_info/code_declaration"
    2) Objet imbriqué: payload["confirmation_info"]["code_declaration"]
    """
    if not isinstance(payload, dict):
        return default

    # 1) clé directe (format "slash")
    if path in payload:
        v = payload.get(path)
        if v not in (None, ""):
            return v

    # 2) dict imbriqué
    cur = payload
    for part in path.split("/"):
        if isinstance(cur, dict) and part in cur:
            cur = cur.get(part)
        else:
            return default

    return cur if cur not in (None, "") else default


def _get_first_path(payload: dict, paths, default=None):
    for p in paths:
        v = _get_path(payload, p, None)
        if v not in (None, ""):
            return v
    return default


def _build_attachments_index(payload: dict):
    """
    Retourne un dict: {question_xpath: attachment_obj}
    Si plusieurs attachments pour le même champ, on garde le premier non supprimé.
    """
    idx = {}
    atts = payload.get("_attachments") or []
    if not isinstance(atts, list):
        return idx

    for a in atts:
        if not isinstance(a, dict):
            continue
        if a.get("is_deleted") is True:
            continue
        qx = a.get("question_xpath")
        if not qx:
            continue
        idx.setdefault(qx, a)
    return idx


def _media_url_for_attachment(att: dict, prefer="medium"):
    """
    Renvoie une URL adaptée :
    - image : prefer medium/small/large si disponible
    - audio/video : download_url
    """
    if not isinstance(att, dict):
        return None

    mimetype = (att.get("mimetype") or "").lower()

    if mimetype.startswith("image/"):
        if prefer == "small" and att.get("download_small_url"):
            return att["download_small_url"]
        if prefer == "large" and att.get("download_large_url"):
            return att["download_large_url"]
        if prefer == "medium" and att.get("download_medium_url"):
            return att["download_medium_url"]
        return att.get("download_url")

    return att.get("download_url")


def _get_media(payload: dict, field_xpath: str, prefer_img="medium"):
    """
    Cherche le média via _attachments (source fiable), sinon retourne le filename simple.
    field_xpath ex: 'confirmation_info/image_drone'
    """
    idx = _build_attachments_index(payload)
    att = idx.get(field_xpath)
    if att:
        return _media_url_for_attachment(att, prefer=prefer_img) or att.get("media_file_basename")

    # fallback: nom de fichier dans le payload
    return _get_path(payload, field_xpath, None)


class OdkConfirmationTerrainTraiteViewSet(viewsets.ModelViewSet):
    """
    CRUD sur les données propres + endpoint de traitement automatique.
    """
    queryset = OdkConfirmationTerrainTraite.objects.all().order_by("-date_insertion")
    serializer_class = OdkConfirmationTerrainTraiteSerializer

    @action(detail=False, methods=["get"], url_path="process_raw_confirmation_auto")
    def process_raw_confirmation_auto(self, request):
        """
        GET /meteo/odk_confirmation_terrain_traite/process_raw_confirmation_auto/

        - prend les N premiers OdkConfirmationJson où traiter=0 et json non null
        - parse le JSON
        - extrait les champs (supporte slash keys et dict imbriqué)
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

                # Si enveloppé (ex: {"data": {...}})
                if "data" in payload and isinstance(payload.get("data"), dict):
                    payload = payload["data"]

                # 2) Extraire champs
                code_declaration = (_get_first_path(payload, [
                    "code_declaration",
                    "confirmation_info/code_declaration",
                    "confirmation/code_declaration",
                    "grp_confirmation/code_declaration",
                ], "") or "").strip()

                constat = _to_int(_get_first_path(payload, [
                    "constat",
                    "confirmation_info/constat",
                    "confirmation/constat",
                    "grp_confirmation/constat",
                ]))

                matricule = (_get_first_path(payload, [
                    "matricule",
                    "confirmation_info/matricule",
                    "confirmation/matricule",
                    "grp_confirmation/matricule",
                ], "") or "").strip()

                point_raw = _get_first_path(payload, [
                    "point",
                    "confirmation_info/point",
                    "confirmation/point",
                    "grp_confirmation/point",
                ])
                lat, lon = _parse_geopoint(point_raw)

                observations = (_get_first_path(payload, [
                    "observations",
                    "confirmation_info/observations",
                    "confirmation/observations",
                    "grp_confirmation/observations",
                ], "") or "").strip()

                # 3) Médias (on prend URL depuis _attachments si possible)
                image = _get_media(payload, "confirmation_info/image", prefer_img="medium")
                audio_note = _get_media(payload, "confirmation_info/audio_note")
                video_clip = _get_media(payload, "confirmation_info/video_clip")  # si champ existe
                image_drone = _get_media(payload, "confirmation_info/image_drone", prefer_img="medium")

                deviceid = _get_first_path(payload, [
                    "deviceid",
                    "DeviceID",
                ], None)

                # 4) Validations minimum
                if not code_declaration:
                    raise ValueError("code_declaration vide")
                if constat is None:
                    raise ValueError("constat manquant ou invalide")
                if not matricule:
                    raise ValueError("matricule vide")
                if not observations:
                    raise ValueError("observations vide")

                data_clean = {
                    "id_json": raw.pk,  # DRF accepte PK pour FK
                    "code_declaration": code_declaration,
                    "constat": constat,
                    "matricule": matricule,
                    "latitude": lat,
                    "longitude": lon,
                    "image": image,
                    "audio_note": audio_note,
                    "video_clip": video_clip,
                    "image_drone": image_drone,
                    "observations": observations,
                    "deviceid": deviceid,
                }

                serializer = OdkConfirmationTerrainTraiteSerializer(data=data_clean)
                serializer.is_valid(raise_exception=True)

                with transaction.atomic():
                    obj = serializer.save()
                    raw.traiter = 1
                    raw.save(update_fields=["traiter"])

                processed += 1
                details.append({
                    "raw_id": raw.pk,
                    "traite_id": obj.pk,
                    "code_declaration": code_declaration,
                    "status": "ok",
                })

            except Exception as e:
                failed += 1
                details.append({
                    "raw_id": getattr(raw, "pk", None),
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
