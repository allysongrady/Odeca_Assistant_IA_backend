from rest_flex_fields import FlexFieldsModelSerializer
from .models import PhotoCatalogue

class PhotoCatalogueSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = PhotoCatalogue
        fields = "__all__"