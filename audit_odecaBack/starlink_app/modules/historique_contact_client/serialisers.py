# serializers.py (version avec relations)
from rest_framework import serializers

from rest_flex_fields.serializers import FlexFieldsModelSerializer
from .models import HistoriqueContactClient, ContactClient, StatutContactClient
from starlink_app.modules.contact_client.serializers import ContactClientSerializer
from starlink_app.modules.statut_contact_client.serialisers import StatutContactClientSerializer
from gestionUtilisateur.modules.admin_user.serialisers import J_AdminUserSerializer2

class J_HistoriqueContactClientSerializer(FlexFieldsModelSerializer):
    # Pour afficher les informations des relations
    ID_CONTACT_CLIENT = serializers.PrimaryKeyRelatedField(read_only=True)
    STATUT_ID = serializers.PrimaryKeyRelatedField(read_only=True)
    USER_ID = serializers.PrimaryKeyRelatedField(read_only=True)
   
    
    class Meta:
        model = HistoriqueContactClient
        fields = "__all__"
        expandable_fields = {
            'ID_CONTACT_CLIENT': ContactClientSerializer,
            'STATUT_ID': StatutContactClientSerializer,
            'USER_ID': J_AdminUserSerializer2,
        }
class I_HistoriqueContactClientSerializer(FlexFieldsModelSerializer):
    class Meta:
        model=ContactClient
        fields="__all__"