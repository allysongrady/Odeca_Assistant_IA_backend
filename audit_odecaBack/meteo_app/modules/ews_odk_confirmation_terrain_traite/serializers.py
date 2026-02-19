from rest_framework import serializers
from django.conf import settings
from .models import OdkConfirmationTerrainTraite


class OdkConfirmationTerrainTraiteSerializer(serializers.ModelSerializer):
    # URLs médias
    image_url = serializers.SerializerMethodField()
    audio_note_url = serializers.SerializerMethodField()
    video_clip_url = serializers.SerializerMethodField()
    image_drone_url = serializers.SerializerMethodField()

    # Label métier
    constat_label = serializers.SerializerMethodField()

    class Meta:
        model = OdkConfirmationTerrainTraite
        fields = [
            "id",
            "id_json",
            "code_declaration",
            "constat",
            "constat_label",
            "matricule",
            "latitude",
            "longitude",
            "image",           # ex: media/odk_confirmation_terrain/image/xxx.jpg
            "image_url",       # ex: http://127.0.0.1:8000/media/odk_confirmation_terrain/image/xxx.jpg
            "audio_note",
            "audio_note_url",
            "video_clip",
            "video_clip_url",
            "image_drone",
            "image_drone_url",
            "observations",
            "deviceid",
            "date_insertion",
        ]
        read_only_fields = ("id", "date_insertion")

    # ----------------------------
    # 1=Confirmé, 2=Rejeté
    # ----------------------------
    def get_constat_label(self, obj):
        return {1: "Confirmé", 2: "Rejeté"}.get(obj.constat, "Inconnu")

    # ----------------------------
    # Nouvelle structure DB:
    # path stocké = "media/...."
    # URL finale = base_url + "/" + path
    # ----------------------------
    def _build_url(self, path: str | None):
        if not path:
            return None

        path = str(path).strip()

        # fallback Kobo (si tu stockes parfois une url complète)
        if path.startswith("http://") or path.startswith("https://"):
            return path

        # On veut une URL absolue
        request = self.context.get("request")
        if request:
            return request.build_absolute_uri("/" + path.lstrip("/"))

        # fallback si pas de request
        base_url = getattr(settings, "BASE_URL", "").rstrip("/")
        return f"{base_url}/" + path.lstrip("/") if base_url else "/" + path.lstrip("/")

    def get_image_url(self, obj):
        return self._build_url(obj.image)

    def get_audio_note_url(self, obj):
        return self._build_url(obj.audio_note)

    def get_video_clip_url(self, obj):
        return self._build_url(obj.video_clip)

    def get_image_drone_url(self, obj):
        return self._build_url(obj.image_drone)
