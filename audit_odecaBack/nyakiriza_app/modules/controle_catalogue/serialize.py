from rest_flex_fields import FlexFieldsModelSerializer
from .models import ControleCatalogue

class ControleCatalogueSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = ControleCatalogue
        fields = "__all__"