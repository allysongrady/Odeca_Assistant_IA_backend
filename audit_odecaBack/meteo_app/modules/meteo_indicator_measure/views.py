# meteo_app/modules/meteo_indicator_measure/views.py
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Count, Avg, Sum, Q, Max, Min
from django.utils import timezone
from datetime import timedelta
from cafe_app.utils import CustomPagination
from .models import MeteoIndicatorMeasure
from .serialisers import (
    MeteoIndicatorMeasureSerializer,
    MeteoIndicatorMeasureRawSerializer,
    InsertMeteoIndicatorMeasureSerializer,
    MeteoIndicatorMeasureSummarySerializer
)
from .filters import MeteoIndicatorMeasureFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .services import MeteoMeasureService

# ==========================
# IMPORTS
# ==========================
import json as pyjson
import re
import os
import uuid
import requests
from django.db import transaction
from django.conf import settings
from django.utils.dateparse import parse_datetime, parse_date

from meteo_app.modules.ews_odk.models import MeteoJsonObservation
from meteo_app.modules.meteo_observation_priority_needs.models import MeteoObservationPriorityNeeds


# ---------------------------------------------------------------------------
# Configuration Kobo
# ---------------------------------------------------------------------------
KOBO_API_TOKEN = getattr(settings, "KOBO_API_TOKEN", None)
KOBO_DOWNLOAD_TIMEOUT = getattr(settings, "KOBO_DOWNLOAD_TIMEOUT", 30)
KOBO_XFORM_ID_ODK = getattr(settings, "KOBO_XFORM_ID_ODK", "aid22XzHSTV658EAEwJqEP")  # ← ici
MEDIA_SUBDIR = "meteo_indicator_measure"

# ---------------------------------------------------------------------------
# Fonctions utilitaires Kobo Media (même logique que confirmation terrain)
# ---------------------------------------------------------------------------

def _build_attachments_index(payload: dict):
    """
    Retourne DEUX index :
    - by_xpath    : { "grp_evidence/photo_1": att_obj, ... }
    - by_basename : { "1771402902480.jpg": att_obj, ... }
    Nécessaire car Kobo n'inclut pas toujours tous les médias avec leur xpath.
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


def _fetch_full_payload_from_kobo(xform_id: str, submission_id: int) -> dict | None:
    """
    Appelle l'API Kobo pour récupérer la soumission complète avec TOUS les attachments.
    Le webhook Kobo envoie parfois un payload incomplet (video_clip absent de _attachments).
    """
    if not KOBO_API_TOKEN or not xform_id or not submission_id:
        return None
    url = f"https://kf.kobotoolbox.org/api/v2/assets/{xform_id}/data/{submission_id}/"
    headers = {"Authorization": f"Token {KOBO_API_TOKEN}"}
    try:
        response = requests.get(url, headers=headers, timeout=KOBO_DOWNLOAD_TIMEOUT)
        response.raise_for_status()
        data = response.json()
        print(f"[fetch_full_payload] Soumission {submission_id} — "
              f"{len(data.get('_attachments', []))} attachments")
        return data
    except Exception as e:
        print(f"[fetch_full_payload] Erreur récupération soumission {submission_id}: {e}")
        return None


def _resolve_media(payload: dict, field_xpath: str, media_type: str, prefer_img: str = "medium") -> str | None:
    """
    Résolution en 3 étapes :
    1. Par question_xpath dans _attachments
    2. Par nom de fichier dans _attachments (cas video_clip/photo absent du xpath)
    3. Fallback : retourne la valeur brute
    """
    by_xpath, by_basename = _build_attachments_index(payload)

    # Étape 1 : par xpath
    att = by_xpath.get(field_xpath)

    # Étape 2 : par nom de fichier
    if att is None:
        raw_filename = payload.get(field_xpath)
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
    return payload.get(field_xpath)


# ==========================
# Helpers existants (inchangés)
# ==========================

def get_user_id(request):
    if not hasattr(request, 'user') or not request.user.is_authenticated:
        return None
    return getattr(request.user, 'id', None) or \
           getattr(request.user, 'pk', None) or \
           getattr(request.user, 'user_id', None) or \
           getattr(request.user, 'admin_id', None)


def _to_float(v):
    if v in (None, ""):
        return None
    try:
        return float(v)
    except Exception:
        return None


def _to_int(v):
    if v in (None, ""):
        return None
    try:
        return int(float(v))
    except Exception:
        return None


def _to_bool(v):
    if v is None:
        return None
    if isinstance(v, bool):
        return v
    s = str(v).strip().lower()
    if s in ("yes", "oui", "true", "1"):
        return True
    if s in ("no", "non", "false", "0"):
        return False
    return None


def _parse_geopoint(gps_str):
    if not gps_str:
        return None, None
    parts = str(gps_str).strip().split()
    if len(parts) < 2:
        return None, None
    return _to_float(parts[0]), _to_float(parts[1])


def _dt(v):
    if not v:
        return None
    return parse_datetime(v)


def _d(v):
    if not v:
        return None
    return parse_date(v)


def _parse_kobo_multiselect_ids(value):
    if value is None:
        return []
    if isinstance(value, list):
        out = []
        for x in value:
            try:
                out.append(int(x))
            except Exception:
                pass
        return [i for i in dict.fromkeys(out) if i > 0]
    if isinstance(value, str):
        s = value.strip()
        if not s:
            return []
        parts = re.split(r"[,\s;]+", s)
        out = []
        for p in parts:
            if not p:
                continue
            try:
                out.append(int(p))
            except Exception:
                pass
        return [i for i in dict.fromkeys(out) if i > 0]
    try:
        i = int(value)
        return [i] if i > 0 else []
    except Exception:
        return []


# ==========================
# ViewSet principal
# ==========================

class MeteoIndicatorMeasureAPIView(viewsets.ModelViewSet):
    queryset = MeteoIndicatorMeasure.objects.all().order_by('-measured_at')
    serializer_class = MeteoIndicatorMeasureSerializer
    filterset_class = MeteoIndicatorMeasureFilter
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    search_fields = [
        'observername', 'observerorg', 'meteocomment',
        'hydrocomment', 'impactcomment', 'quality', 'deviceid',
    ]
    ordering_fields = [
        'id', 'measured_at', 'created_at', 'rain1hmm',
        'rain3hmm', 'householdsaffected', 'peopledisplaced',
        'meteo_rule_id', 'pilier',
    ]
    ordering = ['-measured_at']

    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return InsertMeteoIndicatorMeasureSerializer
        elif self.action == 'raw_data':
            return MeteoIndicatorMeasureRawSerializer
        return MeteoIndicatorMeasureSerializer

    def update(self, request, *args, **kwargs):
        self._last_rule_evaluation = None
        response = super().update(request, *args, **kwargs)
        if getattr(self, '_last_rule_evaluation', None) is not None:
            response.data['rule_evaluation'] = self._last_rule_evaluation
        return response

    def perform_create(self, serializer):
        measure = serializer.save()
        user_id = get_user_id(self.request)
        MeteoMeasureService.create_alert_history(
            measure=measure,
            comment="Création initiale de la mesure",
            admin_id=user_id
        )
        MeteoMeasureService.evaluate_rules_for_measure(measure)

    def perform_update(self, serializer):
        import logging
        logger = logging.getLogger(__name__)
        instance = self.get_object()
        old_level = MeteoMeasureService.determine_alert_level(instance)
        old_status = instance.meteo_status_action_id
        logger.info(f"[UPDATE] Mesure ID={instance.id}, ancien statut={old_status}")
        measure = serializer.save()
        new_level = MeteoMeasureService.determine_alert_level(measure)
        new_status = measure.meteo_status_action_id
        logger.info(f"[UPDATE] Nouveau statut={new_status}")
        user_id = get_user_id(self.request)
        if old_level != new_level:
            logger.info(f"[UPDATE] Niveau changé: {old_level} → {new_level}")
            MeteoMeasureService.create_alert_history(
                measure=measure,
                comment=f"Mise à jour: niveau d'alerte changé de {old_level} à {new_level}",
                admin_id=user_id
            )
        if new_status == 2 and old_status != 2:
            logger.info(f"[UPDATE] Statut passe à 2 → Historique de validation")
            MeteoMeasureService.create_alert_history(
                measure=measure,
                comment="Mesure validée - Statut changé à 2",
                admin_id=user_id
            )
        logger.info(f"[UPDATE] Évaluation des règles pour mesure ID={measure.id}")
        result = MeteoMeasureService.evaluate_rules_for_measure(measure)
        self._last_rule_evaluation = result
        if result.get('alerts_created', 0) > 0:
            logger.info(f"[UPDATE] {result['alerts_created']} alerte(s) créée(s) pour mesure {measure.id}")

    @action(detail=False, methods=['get'])
    def statistics(self, request):
        queryset = self.filter_queryset(self.get_queryset())
        stats = queryset.aggregate(
            total_measures=Count('id'),
            avg_rain_1h=Avg('rain1hmm'),
            avg_rain_3h=Avg('rain3hmm'),
            max_rain_1h=Max('rain1hmm'),
            max_rain_3h=Max('rain3hmm'),
            total_households_affected=Sum('householdsaffected'),
            total_people_displaced=Sum('peopledisplaced'),
            total_injured=Sum('injured'),
            total_deaths=Sum('deaths'),
            validated_count=Count('id', filter=Q(localauthorityvalidated=True)),
            with_photos=Count('id', filter=Q(photo1__isnull=False) | Q(photo2__isnull=False)),
        )
        quality_stats = queryset.values('quality').annotate(count=Count('id')).order_by('-count')
        province_stats = queryset.values('province_id').annotate(
            count=Count('id'), avg_rain=Avg('rain1hmm')
        ).order_by('-count')[:10]
        return Response({
            'global_statistics': stats,
            'by_quality': list(quality_stats),
            'top_provinces': list(province_stats),
            'period': {
                'first_measure': queryset.aggregate(Min('measured_at'))['measured_at__min'],
                'last_measure': queryset.aggregate(Max('measured_at'))['measured_at__max'],
            }
        })

    @action(detail=False, methods=['get'])
    def raw_data(self, request):
        queryset = self.filter_queryset(self.get_queryset())
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = MeteoIndicatorMeasureRawSerializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = MeteoIndicatorMeasureRawSerializer(queryset, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def by_location(self, request):
        province_id = request.query_params.get('province_id')
        commune_id = request.query_params.get('commune_id')
        queryset = self.filter_queryset(self.get_queryset())
        if province_id:
            queryset = queryset.filter(province_id=province_id)
        if commune_id:
            queryset = queryset.filter(commune_id=commune_id)
        location_stats = queryset.values('province_id', 'commune_id').annotate(
            measure_count=Count('id'),
            avg_rain_1h=Avg('rain1hmm'),
            avg_rain_3h=Avg('rain3hmm'),
            total_affected=Sum('householdsaffected'),
            latest_measure=Max('measured_at')
        ).order_by('-measure_count')
        return Response({
            'locations': list(location_stats),
            'total_locations': location_stats.count()
        })

    @action(detail=False, methods=['get'])
    def recent(self, request):
        hours = int(request.query_params.get('hours', 24))
        time_threshold = timezone.now() - timedelta(hours=hours)
        recent_measures = self.get_queryset().filter(
            measured_at__gte=time_threshold
        ).order_by('-measured_at')
        serializer = MeteoIndicatorMeasureSummarySerializer(recent_measures, many=True)
        return Response({
            'period': f'{hours} dernières heures',
            'count': recent_measures.count(),
            'measures': serializer.data
        })

    @action(detail=False, methods=['get'])
    def rain_summary(self, request):
        days = int(request.query_params.get('days', 7))
        start_date = timezone.now() - timedelta(days=days)
        queryset = self.get_queryset().filter(measured_at__gte=start_date)
        rain_stats = queryset.aggregate(
            total_measures=Count('id'),
            avg_rain_1h=Avg('rain1hmm'), max_rain_1h=Max('rain1hmm'), min_rain_1h=Min('rain1hmm'),
            avg_rain_3h=Avg('rain3hmm'), max_rain_3h=Max('rain3hmm'), min_rain_3h=Min('rain3hmm'),
        )
        intensity_1h = queryset.values('rain1hintensity').annotate(count=Count('id')).order_by('-count')
        intensity_3h = queryset.values('rain3hintensity').annotate(count=Count('id')).order_by('-count')
        return Response({
            'period': f'{days} derniers jours',
            'statistics': rain_stats,
            'intensity_distribution_1h': list(intensity_1h),
            'intensity_distribution_3h': list(intensity_3h),
        })

    @action(detail=False, methods=['get'])
    def impact_summary(self, request):
        days = int(request.query_params.get('days', 30))
        start_date = timezone.now() - timedelta(days=days)
        queryset = self.get_queryset().filter(measured_at__gte=start_date)
        impact_stats = queryset.aggregate(
            total_measures=Count('id'),
            total_households=Sum('householdsaffected'),
            total_displaced=Sum('peopledisplaced'),
            total_injured=Sum('injured'),
            total_deaths=Sum('deaths'),
            measures_with_impact=Count('id', filter=Q(
                householdsaffected__gt=0) | Q(peopledisplaced__gt=0) | Q(injured__gt=0) | Q(deaths__gt=0)),
            water_reached_houses=Count('id', filter=Q(waterreacheshouses=True)),
            roads_cut=Count('id', filter=Q(roadcut=True)),
        )
        top_affected = queryset.filter(householdsaffected__gt=0).values(
            'commune_id', 'province_id'
        ).annotate(
            total_affected=Sum('householdsaffected'),
            total_displaced=Sum('peopledisplaced'),
            incident_count=Count('id')
        ).order_by('-total_affected')[:10]
        return Response({
            'period': f'{days} derniers jours',
            'impact_statistics': impact_stats,
            'most_affected_communes': list(top_affected),
        })

    @action(detail=True, methods=['get'])
    def full_details(self, request, pk=None):
        measure = self.get_object()
        serializer = self.get_serializer(measure)
        related_measures = MeteoIndicatorMeasure.objects.filter(
            indicator_id=measure.indicator_id,
            measured_at__gte=measure.measured_at - timedelta(hours=24),
            measured_at__lte=measure.measured_at + timedelta(hours=24)
        ).exclude(id=measure.id).order_by('-measured_at')[:5]
        related_serializer = MeteoIndicatorMeasureSummarySerializer(related_measures, many=True)
        return Response({
            'measure': serializer.data,
            'related_measures': related_serializer.data,
            'has_media': bool(measure.photo1 or measure.photo2 or measure.audionote or measure.videoclip),
            'has_impact': bool(
                measure.householdsaffected or measure.peopledisplaced or
                measure.injured or measure.deaths
            ),
        })

    @action(detail=False, methods=['get'])
    def by_observer(self, request):
        observer_stats = self.get_queryset().values('observername', 'observerorg').annotate(
            measure_count=Count('id'),
            validated_count=Count('id', filter=Q(localauthorityvalidated=True)),
            with_photos=Count('id', filter=Q(photo1__isnull=False) | Q(photo2__isnull=False)),
            latest_measure=Max('measured_at')
        ).order_by('-measure_count')[:20]
        return Response({'top_observers': list(observer_stats)})

    @action(detail=False, methods=['get'])
    def validation_pending(self, request):
        pending = self.get_queryset().filter(
            Q(localauthorityvalidated__isnull=True) | Q(localauthorityvalidated=False)
        ).order_by('-measured_at')
        serializer = MeteoIndicatorMeasureSummarySerializer(pending, many=True)
        return Response({'pending_count': pending.count(), 'measures': serializer.data})

    @action(detail=True, methods=['post'])
    def validate_measure(self, request, pk=None):
        measure = self.get_object()
        authority_name = request.data.get('authority_name', '')
        measure.localauthorityvalidated = True
        measure.authorityname = authority_name
        measure.save()
        return Response({
            'id': measure.id, 'validated': True,
            'authority_name': authority_name,
            'message': 'Mesure validée avec succès'
        })

    # =========================================================
    # 1) TRAITEMENT ODK/KOBO -> meteo_indicator_measure
    # =========================================================
    @action(detail=False, methods=['get'], url_path='process_raw_kobo_auto')
    def process_raw_kobo_auto(self, request):
        LIMIT = 50

        raws = MeteoJsonObservation.objects.filter(
            traiter=0,
            json__isnull=False
        ).filter(
            Q(source__iexact="kobo") | Q(source__isnull=True) | Q(source__exact="odk")
        ).order_by("date_insertion")[:LIMIT]

        if not raws:
            return Response({"message": "Aucune donnée brute ODK à traiter", "processed": 0}, status=status.HTTP_200_OK)

        processed = 0
        failed = 0
        details = []

        for raw in raws:
            try:
  
                payload = pyjson.loads(raw.json)

                # ── Récupérer le payload COMPLET depuis l'API Kobo ──
                xform_id = (
                    payload.get("_xform_id_string")
                    or payload.get("_xform_id")
                    or KOBO_XFORM_ID_ODK  # fallback si absent du webhook
                )
                submission_id = payload.get("_id")
                full_payload = _fetch_full_payload_from_kobo(xform_id, submission_id)
                if full_payload and isinstance(full_payload, dict):
                    payload["_attachments"] = full_payload.get("_attachments", payload.get("_attachments", []))

                # ── Champs textuels (inchangés) ──
                lat, lon = _parse_geopoint(payload.get("grp_id/gps"))
                province_id = _to_int(payload.get("grp_id/province"))
                commune_id = _to_int(payload.get("grp_id/commun`e"))
                zone_id = _to_int(payload.get("grp_id/zone"))
                colline_id = _to_int(payload.get("grp_id/colline"))
                observer_name = payload.get("grp_id/observer_name")
                observer_org = payload.get("grp_id/observer_org")
                start = _dt(payload.get("start"))
                end = _dt(payload.get("end"))
                today = _d(payload.get("today"))
                measured_at = _dt(payload.get("_submission_time")) or start or end or timezone.now()
                deviceid = payload.get("deviceid")
                rain1hmode = payload.get("grp_meteo/rain1h_mode")
                rain1hmm = _to_float(payload.get("grp_meteo/rain1h_mm"))
                rain1hintensity = payload.get("grp_meteo/rain1h_intensity")
                rain3hmode = payload.get("grp_meteo/rain3h_mode")
                rain3hmm = _to_float(payload.get("grp_meteo/rain3h_mm"))
                rain3hintensity = payload.get("grp_meteo/rain3h_intensity")
                wind = payload.get("grp_meteo/wind")
                meteocomment = payload.get("grp_meteo/meteo_comment")
                waterlevelclass = payload.get("grp_hydro/water_level_class")
                watermarkcm = _to_int(payload.get("grp_hydro/water_mark_cm"))
                riverrise30m = payload.get("grp_hydro/river_rise_30m")
                waterreacheshouses = _to_bool(payload.get("grp_hydro/water_reaches_houses"))
                roadcut = _to_bool(payload.get("grp_hydro/road_cut"))
                hydrocomment = payload.get("grp_hydro/hydro_comment")
                householdsaffected = _to_int(payload.get("grp_impact/households_affected"))
                peopledisplaced = _to_int(payload.get("grp_impact/people_displaced"))
                injured = _to_int(payload.get("grp_impact/injured"))
                deaths = _to_int(payload.get("grp_impact/deaths"))
                impactcomment = payload.get("grp_impact/impact_comment")
                priority_needs_raw = payload.get("grp_impact/priority_needs")
                priority_need_ids = _parse_kobo_multiselect_ids(priority_needs_raw)
                localauthorityvalidated = _to_bool(payload.get("grp_evidence/local_authority_validated"))
                authorityname = payload.get("grp_evidence/authority_name")
                rain1hvaluemm = _to_float(payload.get("grp_system/rain1h_value_mm"))
                rain3hvaluemm = _to_float(payload.get("grp_system/rain3h_value_mm"))
                proposedindicatorlevel = payload.get("grp_system/proposed_indicator_level")

                # ── Médias : téléchargement local avant insertion ──
                photo1 = _resolve_media(
                    payload, field_xpath="grp_evidence/photo_1", media_type="image", prefer_img="medium"
                )
                photo2 = _resolve_media(
                    payload, field_xpath="grp_evidence/photo_2", media_type="image", prefer_img="medium"
                )
                audionote = _resolve_media(
                    payload, field_xpath="grp_evidence/audio_note", media_type="audio"
                )
                videoclip = _resolve_media(
                    payload, field_xpath="grp_evidence/video_clip", media_type="video"
                )

                data_b = {
                    "indicator_id": 8,
                    "indicator_type_source_id": 4,
                    "meteo_status_action_id": 1,
                    "admin_id": None,
                    "province_id": province_id,
                    "commune_id": commune_id,
                    "zone_id": zone_id,
                    "colline_id": colline_id,
                    "latitude": lat,
                    "longitude": lon,
                    "measured_at": measured_at,
                    "start": start,
                    "end": end,
                    "today": today,
                    "observeddate": today,
                    "deviceid": deviceid,
                    "observername": observer_name,
                    "observerorg": observer_org,
                    "rain1hmode": rain1hmode,
                    "rain1hmm": rain1hmm,
                    "rain1hintensity": rain1hintensity,
                    "rain1hvaluemm": rain1hvaluemm,
                    "rain3hmode": rain3hmode,
                    "rain3hmm": rain3hmm,
                    "rain3hintensity": rain3hintensity,
                    "rain3hvaluemm": rain3hvaluemm,
                    "wind": wind,
                    "meteocomment": meteocomment,
                    "waterlevelclass": waterlevelclass,
                    "watermarkcm": watermarkcm,
                    "riverrise30m": riverrise30m,
                    "waterreacheshouses": waterreacheshouses,
                    "roadcut": roadcut,
                    "hydrocomment": hydrocomment,
                    "householdsaffected": householdsaffected,
                    "peopledisplaced": peopledisplaced,
                    "injured": injured,
                    "deaths": deaths,
                    "impactcomment": impactcomment,
                    "photo1": photo1,
                    "photo2": photo2,
                    "audionote": audionote,
                    "videoclip": videoclip,
                    "localauthorityvalidated": localauthorityvalidated,
                    "authorityname": authorityname,
                    "proposedindicatorlevel": proposedindicatorlevel,
                }

                data_b = {k: v for k, v in data_b.items() if v is not None}
                serializer = InsertMeteoIndicatorMeasureSerializer(data=data_b)
                serializer.is_valid(raise_exception=True)

                with transaction.atomic():
                    measure = serializer.save()
                    now_ts = timezone.now()
                    if priority_need_ids:
                        rows = [
                            MeteoObservationPriorityNeeds(
                                indicator_measure_id=measure.id,
                                priority_needs_id=pid,
                                created_at=now_ts
                            )
                            for pid in priority_need_ids
                        ]
                        MeteoObservationPriorityNeeds.objects.bulk_create(rows)
                    raw.traiter = 1
                    raw.save(update_fields=["traiter"])

                processed += 1
                details.append({
                    "id_json": raw.id_json,
                    "measure_id": measure.id,
                    "priority_needs_raw": priority_needs_raw,
                    "priority_need_ids": priority_need_ids,
                    "status": "ok",
                    "media": {
                        "photo1": photo1,
                        "photo2": photo2,
                        "audionote": audionote,
                        "videoclip": videoclip,
                    },
                })

            except Exception as e:
                failed += 1
                details.append({"id_json": raw.id_json, "status": "error", "error": str(e)})

        return Response({
            "message": "Traitement automatique ODK terminé",
            "limit": LIMIT,
            "processed": processed,
            "failed": failed,
            "details": details,
        }, status=status.HTTP_200_OK)

    # =========================================================
    # 2) TRAITEMENT STATION METEO -> meteo_indicator_measure
    # =========================================================
    @action(detail=False, methods=['get'], url_path='process_raw_meteo_auto')
    def process_raw_meteo_auto(self, request):
        """
        Station météo — pas de médias Kobo ici, traitement inchangé.
        """
        LIMIT = 50

        raws = MeteoJsonObservation.objects.filter(
            traiter=0,
            json_meteo__isnull=False
        ).filter(
            Q(source__iexact="meteo") | Q(source__iexact="station") | Q(source__iexact="meteo_station") |
            Q(source__isnull=True) | Q(source__exact="")
        ).order_by("date_insertion")[:LIMIT]

        if not raws:
            return Response({"message": "Aucune donnée brute Station météo à traiter", "processed": 0}, status=status.HTTP_200_OK)

        processed = 0
        failed = 0
        details = []

        for raw in raws:
            try:
                payload = pyjson.loads(raw.json_meteo)

                lat = None
                lon = None
                if payload.get("latitude") is not None and payload.get("longitude") is not None:
                    lat = _to_float(payload.get("latitude"))
                    lon = _to_float(payload.get("longitude"))
                if (lat is None or lon is None) and payload.get("gps"):
                    lat, lon = _parse_geopoint(payload.get("gps"))

                province_id = _to_int(payload.get("province_id") or payload.get("province"))
                commune_id = _to_int(payload.get("commune_id") or payload.get("commune"))
                zone_id = _to_int(payload.get("zone_id") or payload.get("zone"))
                colline_id = _to_int(payload.get("colline_id") or payload.get("colline"))

                measured_at = (
                    _dt(payload.get("measured_at"))
                    or _dt(payload.get("obsTimeLocal"))
                    or _dt(payload.get("obs_time_local"))
                    or timezone.now()
                )

                rain1hmm = _to_float(
                    payload.get("rain1hmm") or payload.get("rain_1h") or payload.get("precip_1h")
                    or payload.get("imperial", {}).get("precipRate") or payload.get("precipRate")
                )
                rain3hmm = _to_float(
                    payload.get("rain3hmm") or payload.get("rain_3h") or payload.get("precip_3h")
                )
                rain1hmode = payload.get("rain1hmode") or payload.get("rain1h_mode")
                rain1hintensity = payload.get("rain1hintensity") or payload.get("rain1h_intensity")
                rain3hmode = payload.get("rain3hmode") or payload.get("rain3h_mode")
                rain3hintensity = payload.get("rain3hintensity") or payload.get("rain3h_intensity")
                wind = payload.get("wind") or payload.get("winddir_avg") or payload.get("windDir") or payload.get("winddirAvg")
                meteocomment = payload.get("meteocomment") or payload.get("meteo_comment")
                rain1hvaluemm = _to_float(payload.get("rain1hvaluemm") or payload.get("rain1h_value_mm"))
                rain3hvaluemm = _to_float(payload.get("rain3hvaluemm") or payload.get("rain3h_value_mm"))
                proposedindicatorlevel = payload.get("proposedindicatorlevel") or payload.get("proposed_indicator_level")
                observer_name = payload.get("observername") or payload.get("observer_name") or "STATION"
                observer_org = payload.get("observerorg") or payload.get("observer_org") or "METEO"
                deviceid = payload.get("deviceid") or payload.get("device_id") or payload.get("station_id")
                priority_needs_raw = payload.get("priority_needs") or payload.get("grp_impact/priority_needs")
                priority_need_ids = _parse_kobo_multiselect_ids(priority_needs_raw) if priority_needs_raw else []
                today = _d(payload.get("today"))

                data_b = {
                    "indicator_id": 8,
                    "indicator_type_source_id": 1,
                    "meteo_status_action_id": 1,
                    "admin_id": None,
                    "province_id": province_id,
                    "commune_id": commune_id,
                    "zone_id": zone_id,
                    "colline_id": colline_id,
                    "latitude": lat,
                    "longitude": lon,
                    "measured_at": measured_at,
                    "today": today,
                    "observeddate": today,
                    "deviceid": deviceid,
                    "observername": observer_name,
                    "observerorg": observer_org,
                    "rain1hmode": rain1hmode,
                    "rain1hmm": rain1hmm,
                    "rain1hintensity": rain1hintensity,
                    "rain1hvaluemm": rain1hvaluemm,
                    "rain3hmode": rain3hmode,
                    "rain3hmm": rain3hmm,
                    "rain3hintensity": rain3hintensity,
                    "rain3hvaluemm": rain3hvaluemm,
                    "wind": wind,
                    "meteocomment": meteocomment,
                    "proposedindicatorlevel": proposedindicatorlevel,
                }

                data_b = {k: v for k, v in data_b.items() if v is not None}
                serializer = InsertMeteoIndicatorMeasureSerializer(data=data_b)
                serializer.is_valid(raise_exception=True)

                with transaction.atomic():
                    measure = serializer.save()
                    now_ts = timezone.now()
                    if priority_need_ids:
                        rows = [
                            MeteoObservationPriorityNeeds(
                                indicator_measure_id=measure.id,
                                priority_needs_id=pid,
                                created_at=now_ts
                            )
                            for pid in priority_need_ids
                        ]
                        MeteoObservationPriorityNeeds.objects.bulk_create(rows)
                    raw.traiter = 1
                    raw.save(update_fields=["traiter"])

                processed += 1
                details.append({"id_json": raw.id_json, "measure_id": measure.id, "status": "ok"})

            except Exception as e:
                failed += 1
                details.append({"id_json": raw.id_json, "status": "error", "error": str(e)})

        return Response({
            "message": "Traitement automatique Station météo terminé",
            "limit": LIMIT,
            "processed": processed,
            "failed": failed,
            "details": details,
        }, status=status.HTTP_200_OK)

    # =========================================================
    # HISTORIQUE
    # =========================================================
    @action(detail=True, methods=['get'])
    def with_history(self, request, pk=None):
        result = MeteoMeasureService.get_measure_with_history(pk)
        if not result:
            return Response({'error': 'Mesure non trouvée'}, status=status.HTTP_404_NOT_FOUND)
        from meteo_app.modules.meteo_alert_history.serialisers import MeteoAlertHistorySerializer
        measure_serializer = self.get_serializer(result['measure'])
        history_serializer = MeteoAlertHistorySerializer(result['alert_history'], many=True)
        return Response({
            'measure': measure_serializer.data,
            'alert_history': history_serializer.data,
            'current_alert_level': result['current_level']
        })

    @action(detail=True, methods=['post'])
    def close_alerts(self, request, pk=None):
        comment = request.data.get('comment', 'Alertes fermées manuellement')
        user_id = get_user_id(request)
        closed_count = MeteoMeasureService.close_alert_history(
            measure_id=pk, admin_id=user_id, comment=comment
        )
        return Response({
            'measure_id': pk, 'closed_alerts': closed_count,
            'message': f'{closed_count} alerte(s) fermée(s) avec succès'
        })

    @action(detail=True, methods=['post'])
    def mark_as_diffused(self, request, pk=None):
        measure = self.get_object()
        if getattr(measure, "est_diffuse", 0) == 1:
            return Response({'measure_id': pk, 'est_diffuse': 1,
                             'message': 'Cette mesure est déjà marquée comme diffusée'}, status=status.HTTP_200_OK)
        measure.est_diffuse = 1
        measure.save(update_fields=['est_diffuse'])
        return Response({'measure_id': pk, 'est_diffuse': 1, 'message': 'Mesure marquée comme diffusée avec succès'})

    @action(detail=True, methods=['post'])
    def unmark_as_diffused(self, request, pk=None):
        measure = self.get_object()
        if getattr(measure, "est_diffuse", 0) == 0:
            return Response({'measure_id': pk, 'est_diffuse': 0,
                             'message': 'Cette mesure est déjà marquée comme non diffusée'}, status=status.HTTP_200_OK)
        measure.est_diffuse = 0
        measure.save(update_fields=['est_diffuse'])
        return Response({'measure_id': pk, 'est_diffuse': 0, 'message': 'Mesure marquée comme non diffusée avec succès'})

    @action(detail=False, methods=['post'])
    def bulk_mark_as_diffused(self, request):
        measure_ids = request.data.get('measure_ids', [])
        if not measure_ids:
            return Response({'status': 'error', 'message': 'measure_ids est requis'}, status=status.HTTP_400_BAD_REQUEST)
        updated_count = MeteoIndicatorMeasure.objects.filter(
            id__in=measure_ids, est_diffuse=0
        ).update(est_diffuse=1)
        return Response({
            'status': 'success', 'updated_count': updated_count,
            'message': f'{updated_count} mesure(s) marquée(s) comme diffusée(s) avec succès'
        })

    @action(detail=False, methods=['get'])
    def not_diffused(self, request):
        queryset = self.get_queryset().filter(est_diffuse=0).order_by('-measured_at')
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = self.get_serializer(queryset, many=True)
        return Response({'count': queryset.count(), 'results': serializer.data})

    @action(detail=False, methods=['get'])
    def diffused(self, request):
        queryset = self.get_queryset().filter(est_diffuse=1).order_by('-measured_at')
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = self.get_serializer(queryset, many=True)
        return Response({'count': queryset.count(), 'results': serializer.data})
