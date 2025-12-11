from .serialisers import I_commercial_commande_acha_type_depenseSerializers
from rest_flex_fields.views import FlexFieldsModelViewSet
from .models import commercial_commande_acha_type_depense
from rest_framework.exceptions import ValidationError
from rest_framework import viewsets

class commercial_commande_acha_type_depenseAPIView(viewsets.ReadOnlyModelViewSet):
    queryset = commercial_commande_acha_type_depense.objects.all().order_by('description')
    serializer_class = I_commercial_commande_acha_type_depenseSerializers
    
    def perform_create(self, serializer):
        description = serializer.validated_data.get("description")
        if commercial_commande_acha_type_depense.objects.filter(description__iexact=description).exists():
            raise ValidationError({"detail": "Cette information existe déjà dans le système.","status":"400"})
        serializer.save()