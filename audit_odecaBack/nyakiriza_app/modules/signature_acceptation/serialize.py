from rest_flex_fields import FlexFieldsModelSerializer
from nyakiriza_app.modules.fiche_acceptation.serialize import FicheAcceptationSerializer
from nyakiriza_app.modules.signature_catalogue.serialize import SignatureCatalogueSerializer
from .models import SignatureAcceptation

class SignatureAcceptationSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = SignatureAcceptation
        fields = "__all__"
        expandable_fields = {
            "fiche_id": (FicheAcceptationSerializer, {"source": "fiche_id"}),
            "signature_type_id": (SignatureCatalogueSerializer, {"source": "signature_type_id"})
        }