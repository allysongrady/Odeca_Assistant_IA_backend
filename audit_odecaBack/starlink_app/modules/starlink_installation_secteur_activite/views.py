from .models import starlink_installation_secteur_activite
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import StarlinkInstallationSecteurActiviteSerializer
from cafe_app.utils import CustomPagination


class StarlinkInstallationSecteurActiviteAPIView(FlexFieldsModelViewSet):
    queryset = starlink_installation_secteur_activite.objects.all().order_by("id_secteur_activite")
    serializer_class = StarlinkInstallationSecteurActiviteSerializer
    pagination_class = CustomPagination
    
    search_fields = [
      'secteur_activite',
    ]