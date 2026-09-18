from nyakiriza_app.modules.installation.serialize import InstallationSerializer
from rest_flex_fields import FlexFieldsModelSerializer
from .models import FicheAcceptation


class FicheAcceptationSerializer(FlexFieldsModelSerializer):

    class Meta:
        model = FicheAcceptation
        fields = "__all__"
        expandable_fields = {
            "installation_id": (
                InstallationSerializer,
                {"source": "installation_id"},
            )
        }