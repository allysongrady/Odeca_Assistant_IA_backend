# serializers.py
from rest_framework import serializers

from rest_flex_fields.serializers import FlexFieldsModelSerializer
from starlink_app.modules.statut_contact_client.serialisers import StatutContactClientSerializer
from starlink_app.modules.type_client.serialisers import TypeClientSerializer
from .models import ContactClient


class ContactClientSerializer(FlexFieldsModelSerializer):
    TYPE_CLIENT = serializers.PrimaryKeyRelatedField(read_only=True)
    ID_STATUT_CONTACT = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model=ContactClient
        fields="__all__"
        expandable_fields = {
          'TYPE_CLIENT': TypeClientSerializer,
          'ID_STATUT_CONTACT': StatutContactClientSerializer,
          }

class insertContactClientSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=ContactClient
        fields="__all__"