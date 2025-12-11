from .serialisers import I_commercial_type_boutiqueSerializers
from rest_flex_fields.views import FlexFieldsModelViewSet
from .models import commercial_type_boutique
from rest_framework.exceptions import ValidationError
class commercial_type_boutiqueAPIView(FlexFieldsModelViewSet):
    queryset = commercial_type_boutique.objects.all().order_by('description')
    serializer_class = I_commercial_type_boutiqueSerializers
    
    def perform_create(self, serializer):
        description = serializer.validated_data.get("description")
        if commercial_type_boutique.objects.filter(description__iexact=description).exists():
            raise ValidationError({"detail": "Ce produit existe déjà dans le système.","status":"400"})
        serializer.save()