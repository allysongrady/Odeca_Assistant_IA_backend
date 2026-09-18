from nyakiriza_app.modules.commune.serialize import CommuneSerializer
from rest_flex_fields import FlexFieldsModelSerializer
from .models import Site


class SiteSerializer(FlexFieldsModelSerializer):

    class Meta:
        model = Site
        fields = "__all__"
        expandable_fields = {
            "commune_id": (
                CommuneSerializer,
                {"source": "commune_id"},
            )
        }