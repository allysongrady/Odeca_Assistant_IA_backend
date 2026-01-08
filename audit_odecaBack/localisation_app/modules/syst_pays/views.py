
from .models import syst_pays
from .serialisers import I_syst_paysSerializers
from rest_flex_fields.views import FlexFieldsModelViewSet

class syst_paysAPIView(FlexFieldsModelViewSet):
    queryset = syst_pays.objects.all().order_by('id')
    serializer_class = I_syst_paysSerializers