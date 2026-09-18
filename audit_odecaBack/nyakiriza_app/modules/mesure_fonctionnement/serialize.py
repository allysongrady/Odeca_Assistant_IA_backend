from rest_flex_fields import FlexFieldsModelSerializer
from nyakiriza_app.modules.fiche_acceptation.serialize import FicheAcceptationSerializer
from .models import MesureFonctionnement

class MesureFonctionnementSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MesureFonctionnement
        fields = "__all__"
        expandable_fields = {
            "fiche_id": (FicheAcceptationSerializer, {"source": "fiche_id"})
        }