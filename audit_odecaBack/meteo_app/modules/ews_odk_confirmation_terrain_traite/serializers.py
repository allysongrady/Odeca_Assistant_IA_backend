from rest_framework import serializers
from .models import OdkConfirmationTerrainTraite
from django.conf import settings

class OdkConfirmationTerrainTraiteSerializer(serializers.ModelSerializer):
    class Meta:
        model = OdkConfirmationTerrainTraite
        fields = "__all__"
        read_only_fields = ("id", "date_insertion")
class OdkConfirmationTerrainTraiteSerializer(serializers.ModelSerializer):

    image_url = serializers.SerializerMethodField()
    audio_note_url = serializers.SerializerMethodField()
    video_clip_url = serializers.SerializerMethodField()
    image_drone_url = serializers.SerializerMethodField()

    class Meta:
        model = OdkConfirmationTerrainTraite
        fields = [
            "id",
            "id_json",
            "code_declaration",
            "constat",
            "matricule",
            "latitude",
            "longitude",
            "image",
            "image_url",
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

    def _build_url(self, relative_path):
        if not relative_path:
            return None
        # Si c'est déjà une URL complète (fallback Kobo), on la retourne telle quelle
        if relative_path.startswith("http"):
            return relative_path
        media_url = getattr(settings, "MEDIA_URL", "/media/")
        request = self.context.get("request")
        url = f"{media_url}{relative_path}"
        if request:
            return request.build_absolute_uri(url)
        return url

    def get_image_url(self, obj):
        return self._build_url(obj.image)

    def get_audio_note_url(self, obj):
        return self._build_url(obj.audio_note)

    def get_video_clip_url(self, obj):
        return self._build_url(obj.video_clip)

    def get_image_drone_url(self, obj):
        return self._build_url(obj.image_drone)
