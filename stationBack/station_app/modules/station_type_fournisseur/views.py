from .serialisers import I_station_type_fournisseurSerializers
from rest_flex_fields.views import FlexFieldsModelViewSet
from .models import station_type_fournisseur
from rest_framework.exceptions import ValidationError
class station_type_fournisseurAPIView(FlexFieldsModelViewSet):
    queryset = station_type_fournisseur.objects.all().order_by('description')
    serializer_class = I_station_type_fournisseurSerializers
    
    def perform_create(self, serializer):
        description = serializer.validated_data.get("description")
        if station_type_fournisseur.objects.filter(description__iexact=description).exists():
            raise ValidationError({"detail": "Ce produit existe déjà dans le système.","status":"400"})
        serializer.save()