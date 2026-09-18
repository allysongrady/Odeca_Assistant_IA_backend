from rest_flex_fields import FlexFieldsModelSerializer
from nyakiriza_app.modules.site_reference.serialize import SiteReferenceSerializer
from .models import Installation


class InstallationSerializer(FlexFieldsModelSerializer):

    class Meta:
        model = Installation
        fields = "__all__"
        expandable_fields = {
            "site_reference_id": (
                SiteReferenceSerializer,
                {"source": "site_reference_id"},
            )
        }