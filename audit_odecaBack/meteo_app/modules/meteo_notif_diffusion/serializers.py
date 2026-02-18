"""
Author: Franssen <franssen@mediabox.bi>
Description: Serializers for meteo_notif_diffusion
Date: 2026-02-18
"""

from rest_framework import serializers
from .models import MeteoNotifDiffusion


class MeteoNotifDiffusionSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoNotifDiffusion
        fields = "__all__"
        depth = 0


class InsertMeteoNotifDiffusionSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoNotifDiffusion
        fields = "__all__"
        read_only_fields = ["id_meteo_notif", "created_at"]


class BulkSmsSerializer(serializers.Serializer):
    """
    Body attendu :
    {
      "destinataires": [
          {"nom": "Jean", "telephone": "67452536"},
          {"nom": "Alice", "telephone": "61395170"}
      ],
      "comment": "Bonjour..."
    }
    """
    destinataires = serializers.ListField(
        child=serializers.DictField(),
        allow_empty=False
    )

    comment = serializers.CharField(required=True, allow_blank=False)

    def validate_destinataires(self, value):
        cleaned = []
        for item in value:
            nom = item.get("nom")
            telephone = item.get("telephone")

            if not telephone:
                raise serializers.ValidationError("telephone obligatoire.")

            cleaned.append({
                "nom": nom,
                "telephone": str(telephone).strip()
            })

        return cleaned
