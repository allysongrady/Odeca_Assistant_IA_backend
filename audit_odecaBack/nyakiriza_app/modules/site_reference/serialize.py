from rest_flex_fields import FlexFieldsModelSerializer
from nyakiriza_app.modules.sites_nyakiriza.serialize import SiteSerializer
from .models import SiteReference


class SiteReferenceSerializer(FlexFieldsModelSerializer):

    class Meta:
        model = SiteReference
        fields = "__all__"
        expandable_fields = {
            "site_id": (
                SiteSerializer,
                {"source": "site_id"},
            )
        }