# meteo_app/modules/ews_odk_confirmation_terrain_traite/views.py
import json as pyjson
import os
import uuid
import requests

from django.db import transaction
from django.conf import settings
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status

from meteo_app.modules.ews_odk_confirmation_terrain.models import OdkConfirmationJson
from .models import OdkConfirmationTerrainTraite
from .serializers import OdkConfirmationTerrainTraiteSerializer


# ---------------------------------------------------------------------------
# Configuration Kobo
# ---------------------------------------------------------------------------
KOBO_API_TOKEN = getattr(settings, "KOBO_API_TOKEN", None)
KOBO_DOWNLOAD_TIMEOUT = getattr(settings, "KOBO_DOWNLOAD_TIMEOUT", 30)
MEDIA_SUBDIR = "odk_confirmation_terrain"


# ---------------------------------------------------------------------------
# Helpers utilitaires
# ---------------------------------------------------------------------------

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
    if not isinstance(payload, dict):
        return default
    if path in payload:
        v = payload.get(path)
        if v not in (None, ""):
            return v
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
    Retourne DEUX index :
    - by_xpath    : { "confirmation_info/image": att_obj, ... }
    - by_basename : { "1771402928860.mp4": att_obj, ... }
    """
    by_xpath = {}
    by_basename = {}
    atts = payload.get("_attachments") or []
    if not isinstance(atts, list):
        return by_xpath, by_basename
    for a in atts:
        if not isinstance(a, dict):
            continue
        if a.get("is_deleted") is True:
            continue
        qx = a.get("question_xpath")
        if qx:
            by_xpath.setdefault(qx, a)
        basename = a.get("media_file_basename") or ""
        if basename:
            by_basename[basename] = a
    return by_xpath, by_basename


def _media_url_for_attachment(att: dict, prefer="medium"):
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


# ---------------------------------------------------------------------------
# NOUVEAU : récupérer le payload complet depuis l'API Kobo
# ---------------------------------------------------------------------------

def _fetch_full_payload_from_kobo(xform_id: str, submission_id: int) -> dict | None:
    """
    Appelle l'API Kobo pour récupérer la soumission complète avec TOUS les attachments.

    Le webhook Kobo envoie parfois un payload incomplet (certains médias absents
    de _attachments). L'API retourne toujours la version complète.

    URL : GET /api/v2/assets/{xform_id}/data/{submission_id}/
    """
    if not KOBO_API_TOKEN:
        return None
    if not xform_id or not submission_id:
        return None

    url = f"https://kf.kobotoolbox.org/api/v2/assets/{xform_id}/data/{submission_id}/"
    headers = {"Authorization": f"Token {KOBO_API_TOKEN}"}

    try:
        response = requests.get(url, headers=headers, timeout=KOBO_DOWNLOAD_TIMEOUT)
        response.raise_for_status()
        data = response.json()
        print(f"[fetch_full_payload] Soumission {submission_id} récupérée — "
              f"{len(data.get('_attachments', []))} attachments")
        return data
    except Exception as e:
        print(f"[fetch_full_payload] Erreur récupération soumission {submission_id}: {e}")
        return None


# ---------------------------------------------------------------------------
# Téléchargement et sauvegarde locale des médias
# ---------------------------------------------------------------------------

_ALLOWED_EXTENSIONS = {
    "image": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".tiff", ".bmp"},
    "audio": {".mp3", ".wav", ".ogg", ".m4a", ".aac", ".flac"},
    "video": {".mp4", ".avi", ".mov", ".mkv", ".webm", ".3gp"},
}


def _safe_extension(filename: str, media_type: str) -> str:
    defaults = {"image": ".jpg", "audio": ".mp3", "video": ".mp4"}
    if not filename:
        return defaults.get(media_type, ".bin")
    _, ext = os.path.splitext(filename.lower())
    if ext in _ALLOWED_EXTENSIONS.get(media_type, set()):
        return ext
    return defaults.get(media_type, ".bin")


def _local_save_dir(media_type: str) -> str:
    media_root = getattr(settings, "MEDIA_ROOT", "media")
    folder = os.path.join(media_root, MEDIA_SUBDIR, media_type)
    os.makedirs(folder, exist_ok=True)
    return folder


def _relative_path(abs_path: str) -> str:
    media_root = getattr(settings, "MEDIA_ROOT", "media")
    try:
        rel = os.path.relpath(abs_path, media_root)
        return rel.replace("\\", "/")
    except ValueError:
        return abs_path.replace("\\", "/")


def download_media_from_kobo(url: str, media_type: str, original_filename: str = None) -> str | None:
    if not url:
        return None
    headers = {}
    if KOBO_API_TOKEN:
        headers["Authorization"] = f"Token {KOBO_API_TOKEN}"
    try:
        response = requests.get(url, headers=headers, timeout=KOBO_DOWNLOAD_TIMEOUT, stream=True)
        response.raise_for_status()
        filename_hint = original_filename or ""
        if not filename_hint:
            cd = response.headers.get("Content-Disposition", "")
            if "filename=" in cd:
                filename_hint = cd.split("filename=")[-1].strip().strip('"')
        ext = _safe_extension(filename_hint, media_type)
        unique_name = f"{uuid.uuid4().hex}{ext}"
        save_dir = _local_save_dir(media_type)
        abs_path = os.path.join(save_dir, unique_name)
        with open(abs_path, "wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
        return _relative_path(abs_path)
    except requests.exceptions.RequestException as e:
        print(f"[download_media_from_kobo] Erreur téléchargement {url}: {e}")
        return None
    except OSError as e:
        print(f"[download_media_from_kobo] Erreur écriture fichier: {e}")
        return None


def _resolve_media(payload: dict, field_xpath: str, media_type: str, prefer_img: str = "medium") -> str | None:
    """
    Résolution en 3 étapes :
    1. Par question_xpath dans _attachments
    2. Par nom de fichier dans _attachments (sécurité supplémentaire)
    3. Fallback : retourne la valeur brute
    """
    by_xpath, by_basename = _build_attachments_index(payload)

    # Étape 1 : par xpath
    att = by_xpath.get(field_xpath)

    # Étape 2 : par nom de fichier
    if att is None:
        raw_filename = _get_path(payload, field_xpath, None)
        if raw_filename and isinstance(raw_filename, str):
            basename = os.path.basename(raw_filename)
            att = by_basename.get(basename)

    # Attachment trouvé → télécharger
    if att:
        kobo_url = _media_url_for_attachment(att, prefer=prefer_img)
        original_filename = att.get("media_file_basename") or att.get("filename")
        if kobo_url:
            local_path = download_media_from_kobo(kobo_url, media_type, original_filename)
            if local_path:
                return local_path
            return kobo_url  # fallback URL Kobo si téléchargement échoué
        return att.get("media_file_basename")

    # Étape 3 : valeur brute
    return _get_path(payload, field_xpath, None)


# ---------------------------------------------------------------------------
# ViewSet
# ---------------------------------------------------------------------------

class OdkConfirmationTerrainTraiteViewSet(viewsets.ModelViewSet):
    queryset = OdkConfirmationTerrainTraite.objects.all().order_by("-date_insertion")
    serializer_class = OdkConfirmationTerrainTraiteSerializer

    @action(detail=False, methods=["get"], url_path="process_raw_confirmation_auto")
    def process_raw_confirmation_auto(self, request):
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
                # 1) Charger payload depuis la base
                payload = raw.json
                if isinstance(payload, str):
                    payload = pyjson.loads(payload)
                if not isinstance(payload, dict):
                    raise ValueError("Le champ json n'est pas un objet JSON (dict)")
                if "data" in payload and isinstance(payload.get("data"), dict):
                    payload = payload["data"]

                # 2) Récupérer le payload COMPLET depuis l'API Kobo
                #    car le webhook envoie parfois _attachments incomplets (ex: video_clip absent)
                xform_id = payload.get("_xform_id_string")
                submission_id = payload.get("_id")
                full_payload = _fetch_full_payload_from_kobo(xform_id, submission_id)

                # On utilise le payload complet si disponible, sinon on garde le local
                if full_payload and isinstance(full_payload, dict):
                    # On fusionne : on garde les données du payload local
                    # mais on remplace _attachments par la version complète de l'API
                    payload["_attachments"] = full_payload.get("_attachments", payload.get("_attachments", []))

                # 3) Extraire champs textuels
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

                deviceid = _get_first_path(payload, ["deviceid", "DeviceID"], None)

                # 4) Médias — téléchargement local avec payload complet
                image = _resolve_media(
                    payload,
                    field_xpath="confirmation_info/image",
                    media_type="image",
                    prefer_img="medium",
                )
                audio_note = _resolve_media(
                    payload,
                    field_xpath="confirmation_info/audio_note",
                    media_type="audio",
                )
                video_clip = _resolve_media(
                    payload,
                    field_xpath="confirmation_info/video_clip",
                    media_type="video",
                )
                image_drone = _resolve_media(
                    payload,
                    field_xpath="confirmation_info/image_drone",
                    media_type="image",
                    prefer_img="medium",
                )

                # 5) Validations minimum
                if not code_declaration:
                    raise ValueError("code_declaration vide")
                if constat is None:
                    raise ValueError("constat manquant ou invalide")
                if not matricule:
                    raise ValueError("matricule vide")
                if not observations:
                    raise ValueError("observations vide")

                data_clean = {
                    "id_json": raw.pk,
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
                    "media": {
                        "image": image,
                        "audio_note": audio_note,
                        "video_clip": video_clip,
                        "image_drone": image_drone,
                    },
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
    # ---------------------------------------------------------------------------
# ViewSet
# ---------------------------------------------------------------------------

class OdkConfirmationTerrainTraiteViewSet(viewsets.ModelViewSet):
    queryset = OdkConfirmationTerrainTraite.objects.all().order_by("-date_insertion")
    serializer_class = OdkConfirmationTerrainTraiteSerializer

    # -------------------------------------------------------------------------
    # GET par code_declaration
    # -------------------------------------------------------------------------
    @action(detail=False, methods=["get"], url_path="by_code")
    def by_code(self, request):
        """
        GET /meteo/odk_confirmation_terrain_traite/by_code/?code=125-vw
        Retourne la dernière ligne correspondant au code_declaration fourni.
        """
        code = request.query_params.get("code", "").strip()

        if not code:
            return Response(
                {"error": "Paramètre 'code' requis. Ex: ?code=125-vw"},
                status=status.HTTP_400_BAD_REQUEST
            )

        obj = (
            OdkConfirmationTerrainTraite.objects
            .filter(code_declaration__iexact=code)
            .order_by("-date_insertion")
            .first()
        )

        if not obj:
            return Response(
                {"error": f"Aucune confirmation trouvée pour le code '{code}'"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = OdkConfirmationTerrainTraiteSerializer(obj, context={"request": request})
        return Response(serializer.data, status=status.HTTP_200_OK)

    # -------------------------------------------------------------------------
    # Traitement automatique
    # -------------------------------------------------------------------------
    @action(detail=False, methods=["get"], url_path="process_raw_confirmation_auto")
    def process_raw_confirmation_auto(self, request):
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
                payload = raw.json
                if isinstance(payload, str):
                    payload = pyjson.loads(payload)
                if not isinstance(payload, dict):
                    raise ValueError("Le champ json n'est pas un objet JSON (dict)")
                if "data" in payload and isinstance(payload.get("data"), dict):
                    payload = payload["data"]

                # Récupérer le payload COMPLET depuis l'API Kobo
                xform_id = payload.get("_xform_id_string")
                submission_id = payload.get("_id")
                full_payload = _fetch_full_payload_from_kobo(xform_id, submission_id)
                if full_payload and isinstance(full_payload, dict):
                    payload["_attachments"] = full_payload.get("_attachments", payload.get("_attachments", []))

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

                deviceid = _get_first_path(payload, ["deviceid", "DeviceID"], None)

                image = _resolve_media(
                    payload, field_xpath="confirmation_info/image",
                    media_type="image", prefer_img="medium",
                )
                audio_note = _resolve_media(
                    payload, field_xpath="confirmation_info/audio_note",
                    media_type="audio",
                )
                video_clip = _resolve_media(
                    payload, field_xpath="confirmation_info/video_clip",
                    media_type="video",
                )
                image_drone = _resolve_media(
                    payload, field_xpath="confirmation_info/image_drone",
                    media_type="image", prefer_img="medium",
                )

                if not code_declaration:
                    raise ValueError("code_declaration vide")
                if constat is None:
                    raise ValueError("constat manquant ou invalide")
                if not matricule:
                    raise ValueError("matricule vide")
                if not observations:
                    raise ValueError("observations vide")

                data_clean = {
                    "id_json": raw.pk,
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
                    "media": {
                        "image": image,
                        "audio_note": audio_note,
                        "video_clip": video_clip,
                        "image_drone": image_drone,
                    },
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
