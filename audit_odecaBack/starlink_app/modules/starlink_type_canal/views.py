from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from .models import starlink_type_canal
from .serialisers import  I_starlink_type_canalSerializer

class starlink_type_canalAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = starlink_type_canal.objects.all().order_by("id")
    serializer_class = I_starlink_type_canalSerializer
    search_fields = ['description']
