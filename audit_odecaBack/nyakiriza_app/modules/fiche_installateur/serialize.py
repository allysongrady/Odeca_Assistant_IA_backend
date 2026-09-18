from rest_flex_fields import FlexFieldsModelSerializer
from nyakiriza_app.modules.fiche_acceptation.serialize import FicheAcceptationSerializer
from nyakiriza_app.modules.installateur.serialize import InstallateurSerializer
from .models import FicheInstallateur

class FicheInstallateurSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = FicheInstallateur
        fields = "__all__"
        expandable_fields = {
            "fiche_id": (FicheAcceptationSerializer, {"source": "fiche_id"}),
            "installateur_id": (InstallateurSerializer, {"source": "installateur_id"})
        }