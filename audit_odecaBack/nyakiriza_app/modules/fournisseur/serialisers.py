from rest_framework import serializers
from rest_flex_fields.serializers import FlexFieldsModelSerializer

from .models import fournisseur
from localisation_app.modules.syst_pays.serialisers import I_syst_paysSerializers
from nyakiriza_app.modules.devises.serialisers import DeviseSerializer


class J_fournisseurSerializer(FlexFieldsModelSerializer):
    pays_id = serializers.PrimaryKeyRelatedField(read_only=True)
    devise_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = fournisseur
        fields = "__all__"
        expandable_fields = {
            "pays_id": I_syst_paysSerializers,
            "devise_id": DeviseSerializer,
        }


class I_fournisseurSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = fournisseur
        fields = "__all__"
