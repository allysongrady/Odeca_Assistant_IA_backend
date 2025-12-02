from .serialisers import I_syst_produitSerializers
from rest_flex_fields.views import FlexFieldsModelViewSet
from .models import syst_produit
class syst_produitAPIView(FlexFieldsModelViewSet):
    queryset = syst_produit.objects.all().order_by('description')
    serializer_class = I_syst_produitSerializers