from rest_flex_fields import FlexFieldsModelSerializer
from nyakiriza_app.modules.fiche_acceptation.serialize import FicheAcceptationSerializer
from nyakiriza_app.modules.photo_catalogue.serialize import PhotoCatalogueSerializer
from .models import PhotoAcceptation

class PhotoAcceptationSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = PhotoAcceptation
        fields = "__all__"
        expandable_fields = {
            "fiche_id": (FicheAcceptationSerializer, {"source": "fiche_id"}),
            "photo_type_id": (PhotoCatalogueSerializer, {"source": "photo_type_id"})
        }