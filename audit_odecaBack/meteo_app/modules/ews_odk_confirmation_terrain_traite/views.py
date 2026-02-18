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
# Configuration Kobo (à mettre dans settings.py si possible)
# ---------------------------------------------------------------------------
# Dans settings.py, ajoutez :
#   KOBO_API_TOKEN = "votre_token_kobo"
#   KOBO_DOWNLOAD_TIMEOUT = 30   # secondes
KOBO_API_TOKEN = getattr(settings, "KOBO_API_TOKEN", None)
KOBO_DOWNLOAD_TIMEOUT = getattr(settings, "KOBO_DOWNLOAD_TIMEOUT", 30)

# Dossier de stockage local des médias (relatif à MEDIA_ROOT)
# Résultat final sur disque : settings.MEDIA_ROOT / odk_confirmation_terrain / {type} / fichier
MEDIA_SUBDIR = "odk_confirmation_terrain"


# ---------------------------------------------------------------------------
# Helpers utilitaires (inchangés)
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
    """
    idx = _build_attachments_index(payload)
    att = idx.get(field_xpath)
    if att:
        return _media_url_for_attachment(att, prefer=prefer_img) or att.get("media_file_basename")

    return _get_path(payload, field_xpath, None)


# ---------------------------------------------------------------------------
# NOUVEAU : téléchargement et sauvegarde locale des médias
# ---------------------------------------------------------------------------

# Extensions autorisées par type de média (sécurité basique)
_ALLOWED_EXTENSIONS = {
    "image":  {".jpg", ".jpeg", ".png", ".gif", ".webp", ".tiff", ".bmp"},
    "audio":  {".mp3", ".wav", ".ogg", ".m4a", ".aac", ".flac"},
    "video":  {".mp4", ".avi", ".mov", ".mkv", ".webm", ".3gp"},
}


def _safe_extension(filename: str, media_type: str) -> str:
    """
    Retourne l'extension du fichier si elle est autorisée pour ce type,
    sinon retourne une extension par défaut.
    """
    defaults = {"image": ".jpg", "audio": ".mp3", "video": ".mp4"}
    if not filename:
        return defaults.get(media_type, ".bin")

    _, ext = os.path.splitext(filename.lower())
    allowed = _ALLOWED_EXTENSIONS.get(media_type, set())
    if ext in allowed:
        return ext
    return defaults.get(media_type, ".bin")


def _local_save_dir(media_type: str) -> str:
    """
    Construit et crée si nécessaire le dossier de destination.
    Chemin absolu : settings.MEDIA_ROOT/odk_confirmation_terrain/<media_type>/
    """
    media_root = getattr(settings, "MEDIA_ROOT", "media")
    folder = os.path.join(media_root, MEDIA_SUBDIR, media_type)
    os.makedirs(folder, exist_ok=True)
    return folder


def _relative_path(abs_path: str) -> str:
    media_root = getattr(settings, "MEDIA_ROOT", "media")
    try:
        rel = os.path.relpath(abs_path, media_root)
        # Normaliser les séparateurs en slash (compatible Linux/Windows/URL)
        return rel.replace("\\", "/")
    except ValueError:
        return abs_path.replace("\\", "/")


def download_media_from_kobo(url: str, media_type: str, original_filename: str = None) -> str | None:
    """
    Télécharge un fichier média depuis une URL Kobo et le sauvegarde localement.

    Paramètres :
        url              : URL de téléchargement Kobo
        media_type       : "image", "audio" ou "video"
        original_filename: nom original du fichier (pour déduire l'extension)

    Retourne :
        Le chemin RELATIF (par rapport à MEDIA_ROOT) du fichier sauvegardé,
        à stocker en base de données.
        Retourne None en cas d'échec.
    """
    if not url:
        return None

    # -- Préparer les headers d'authentification Kobo --
    headers = {}
    if KOBO_API_TOKEN:
        # Kobo accepte "Token <token>" ou "Bearer <token>" selon la version
        headers["Authorization"] = f"Token {KOBO_API_TOKEN}"

    try:
        # stream=True pour ne pas charger tout en mémoire d'un coup
        response = requests.get(
            url,
            headers=headers,
            timeout=KOBO_DOWNLOAD_TIMEOUT,
            stream=True,
        )
        response.raise_for_status()  # lève une exception si 4xx/5xx

        # -- Déduire l'extension --
        # Priorité : nom du fichier original > Content-Disposition > défaut
        filename_hint = original_filename or ""
        if not filename_hint:
            content_disposition = response.headers.get("Content-Disposition", "")
            if "filename=" in content_disposition:
                filename_hint = content_disposition.split("filename=")[-1].strip().strip('"')

        ext = _safe_extension(filename_hint, media_type)

        # -- Générer un nom de fichier unique --
        unique_name = f"{uuid.uuid4().hex}{ext}"

        # -- Dossier de destination --
        save_dir = _local_save_dir(media_type)
        abs_path = os.path.join(save_dir, unique_name)

        # -- Écrire le fichier par blocs de 8 Ko --
        with open(abs_path, "wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)

        # -- Retourner le chemin relatif à stocker en base --
        return _relative_path(abs_path)

    except requests.exceptions.RequestException as e:
        # On log l'erreur mais on ne bloque pas le traitement global
        print(f"[download_media_from_kobo] Erreur téléchargement {url}: {e}")
        return None
    except OSError as e:
        print(f"[download_media_from_kobo] Erreur écriture fichier: {e}")
        return None


def _resolve_media(payload: dict, field_xpath: str, media_type: str, prefer_img: str = "medium") -> str | None:
    """
    Version améliorée de _get_media :
    1. Récupère l'URL Kobo via les attachments
    2. Télécharge le fichier localement
    3. Retourne le chemin local (relatif)

    Si le téléchargement échoue, retourne l'URL Kobo brute en fallback
    (ou le nom de fichier simple) pour ne pas perdre la référence.
    """
    idx = _build_attachments_index(payload)
    att = idx.get(field_xpath)

    if att:
        kobo_url = _media_url_for_attachment(att, prefer=prefer_img)
        original_filename = att.get("media_file_basename") or att.get("filename")

        if kobo_url:
            local_path = download_media_from_kobo(kobo_url, media_type, original_filename)
            if local_path:
                return local_path
            # Fallback : on garde l'URL Kobo si le téléchargement a échoué
            return kobo_url

        return att.get("media_file_basename")

    # Pas d'attachment trouvé : on tente quand même si c'est une URL
    raw_value = _get_path(payload, field_xpath, None)
    if raw_value and isinstance(raw_value, str) and raw_value.startswith("http"):
        local_path = download_media_from_kobo(raw_value, media_type)
        if local_path:
            return local_path

    return raw_value


# ---------------------------------------------------------------------------
# ViewSet (inchangé sauf l'appel aux médias)
# ---------------------------------------------------------------------------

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
        - télécharge les médias (image, audio, video) depuis Kobo vers le serveur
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

                # 2) Extraire champs textuels (inchangé)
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

                deviceid = _get_first_path(payload, [
                    "deviceid",
                    "DeviceID",
                ], None)

                # 3) Médias — NOUVEAU : téléchargement local avant insertion
                #    _resolve_media remplace _get_media :
                #    il télécharge le fichier et retourne le chemin local relatif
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

                # 4) Validations minimum (inchangé)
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
                    "image": image,           # chemin local ex: "odk_confirmation_terrain/image/abc123.jpg"
                    "audio_note": audio_note,  # chemin local ex: "odk_confirmation_terrain/audio/def456.mp3"
                    "video_clip": video_clip,  # chemin local ex: "odk_confirmation_terrain/video/ghi789.mp4"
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
                    # Indique si les médias ont bien été téléchargés localement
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