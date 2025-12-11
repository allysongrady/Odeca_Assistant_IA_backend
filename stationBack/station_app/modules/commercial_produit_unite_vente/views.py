from .serialisers import I_commercial_produit_unite_venteSerializers
from rest_flex_fields.views import FlexFieldsModelViewSet
from .models import commercial_produit_unite_vente
from rest_framework.exceptions import ValidationError
from rest_framework import viewsets


class commercial_produit_unite_venteAPIView(viewsets.ReadOnlyModelViewSet):
    queryset = commercial_produit_unite_vente.objects.all().order_by('description')
    serializer_class = I_commercial_produit_unite_venteSerializers
    
    def perform_create(self, serializer):
        description = serializer.validated_data.get("description")
        if commercial_produit_unite_vente.objects.filter(description__iexact=description).exists():
            raise ValidationError({"detail": "Ce produit existe déjà dans le système.","status":"400"})
        serializer.save()