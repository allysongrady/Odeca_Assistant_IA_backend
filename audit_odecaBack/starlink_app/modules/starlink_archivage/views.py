from .serialisers import (
    J_starlink_archivageSerializer,
    I_starlink_archivageSerializer,
)
from .models import starlink_archivage
from .filters import starlink_archivageFilter

from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin


class starlink_archivageAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = starlink_archivage.objects.all().order_by("id")
    serializer_class_read = J_starlink_archivageSerializer
    serializer_class_write = I_starlink_archivageSerializer

    filterset_class = starlink_archivageFilter
    # filterset_fields = [
    #   'user_id',
    #   'id_type_doc',
    #   'user_id__profil_id',
    #   'user_id__fonction_id',
    # ]

    permit_list_expands = [
        "user_id",
        "id_type_doc",
        "user_id.profil_id",
        "user_id.fonction_id",
    ]
    search_fields = [
        "description",
        "metadonnees",  
        "id_type_doc__desc_type_doc",
        "user_id__prenom",
        "user_id__telephone",
        "user_id__email_pro",
        "user_id__profil_id__profil_descr",
    ]
