from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin

from .models import starlink_type_mouvement
from .serialisers import I_starlink_type_mouvementSerializer


class starlink_type_mouvementAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = starlink_type_mouvement.objects.all().order_by('id')
    serializer_class = I_starlink_type_mouvementSerializer
    search_fields = ['description', 'code', 'label']
