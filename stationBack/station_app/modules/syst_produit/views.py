from .serialisers import I_syst_produitSerializers
from rest_flex_fields.views import FlexFieldsModelViewSet
from .models import syst_produit
from rest_framework.exceptions import ValidationError
class syst_produitAPIView(FlexFieldsModelViewSet):
    queryset = syst_produit.objects.all().order_by('description')
    serializer_class = I_syst_produitSerializers
    
    def perform_create(self, serializer):
        description = serializer.validated_data.get("description")
        if syst_produit.objects.filter(description__iexact=description).exists():
            raise ValidationError({"detail": "Ce produit existe déjà dans le système.","status":"400"})
        serializer.save()