from .models import SystFonction
from .serialisers import I_SystFonctionSerializer
from rest_flex_fields.views import FlexFieldsModelViewSet

class SystFonctionViewSet(FlexFieldsModelViewSet):
    queryset = SystFonction.objects.all().order_by('id')
    serializer_class = I_SystFonctionSerializer
    filterset_fields = ['code_societe']