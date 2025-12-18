
from .serialisers import I_syst_societe_config_monnaieSerializers, J_syst_societe_config_monnaieSerializers
from rest_flex_fields.views import FlexFieldsModelViewSet
from .models import syst_societe_config_monnaie
from mixin import DynamicExpandMixin

class syst_societe_config_monnaieAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = syst_societe_config_monnaie.objects.all().order_by('id')
    serializer_class_read = J_syst_societe_config_monnaieSerializers 
    serializer_class_write = I_syst_societe_config_monnaieSerializers
    filterset_fields = ['code_societe','devise_id']
    permit_list_expands = ['devise_id']