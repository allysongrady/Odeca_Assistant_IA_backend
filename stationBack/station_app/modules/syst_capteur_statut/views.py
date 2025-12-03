from .serialisers import I_syst_capteur_statutSerializers
from rest_flex_fields.views import FlexFieldsModelViewSet
from .models import syst_capteur_statut
class syst_capteur_statutAPIView(FlexFieldsModelViewSet):
    queryset = syst_capteur_statut.objects.all().order_by('description')
    serializer_class = I_syst_capteur_statutSerializers