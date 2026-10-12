from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import serializers as drf_serializers
from django.db import transaction

from .models import starlink_facture_echeance
from .serializers import StarlinkFactureEcheanceSerializer
from ..starlink_facture.models import starlink_facture


class StarLinkFactureEcheanceAPIView(viewsets.ModelViewSet):
    queryset = starlink_facture_echeance.objects.all()
    serializer_class = StarlinkFactureEcheanceSerializer

    def get_queryset(self):
        qs = super().get_queryset()
        facture_id = self.request.query_params.get("facture_id")
        if facture_id:
            qs = qs.filter(facture_id=facture_id)
        return qs

    @action(detail=False, methods=["post"], url_path="set")
    @transaction.atomic
    def set_echeances(self, request):
        """
        Remplace toutes les écheances d'une facture.
        Body: { "facture_id": 42, "echeance_ids": [1, 2, 3] }
        """
        facture_id = request.data.get("facture_id")
        echeance_ids = request.data.get("echeance_ids", [])

        if not facture_id:
            raise drf_serializers.ValidationError({"facture_id": "Ce champ est requis."})

        if not starlink_facture.objects.filter(pk=facture_id).exists():
            raise drf_serializers.ValidationError({"facture_id": "Facture introuvable."})

        # Supprimer les anciennes et recréer
        starlink_facture_echeance.objects.filter(facture_id=facture_id).delete()

        created = []
        for eid in echeance_ids:
            obj = starlink_facture_echeance.objects.create(
                facture_id_id=facture_id,
                echeance_id_id=eid,
            )
            created.append(obj)

        return Response(
            StarlinkFactureEcheanceSerializer(created, many=True).data,
            status=status.HTTP_200_OK,
        )
