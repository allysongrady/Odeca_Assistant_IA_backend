from rest_flex_fields import FlexFieldsModelSerializer
from .models import SignatureCatalogue

class SignatureCatalogueSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = SignatureCatalogue
        fields = "__all__"