from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from .models import StarlinkCanaux
from .serialisers import  I_StarlinkCanauxSerializer

class StarlinkCanauxAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkCanaux.objects.all().order_by("id")
    serializer_class = I_StarlinkCanauxSerializer
    search_fields = ['description']
