from rest_flex_fields import FlexFieldsModelSerializer
from nyakiriza_app.modules.fiche_acceptation.serialize import FicheAcceptationSerializer
from nyakiriza_app.modules.controle_catalogue.serialize import ControleCatalogueSerializer
from .models import ControleReponse


class ControleReponseSerializer(FlexFieldsModelSerializer):

    class Meta:
        model = ControleReponse
        fields = "__all__"
        expandable_fields = {
            "fiche_id": (FicheAcceptationSerializer, {"source": "fiche_id"}),
            "controle_id": (ControleCatalogueSerializer, {"source": "controle_id"}),
        }