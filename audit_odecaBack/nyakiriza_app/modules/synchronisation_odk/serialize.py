from rest_flex_fields import FlexFieldsModelSerializer
from nyakiriza_app.modules.fiche_acceptation.serialize import FicheAcceptationSerializer
from .models import SynchronisationOdk

class SynchronisationOdkSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = SynchronisationOdk
        fields = "__all__"
        expandable_fields = {
            "fiche_id": (FicheAcceptationSerializer, {"source": "fiche_id"})
        }