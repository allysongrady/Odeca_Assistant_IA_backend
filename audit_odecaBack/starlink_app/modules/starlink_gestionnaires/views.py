from .serialisers import (
    J_StarlinkGestionnairesSerializer,
    I_StarlinkGestionnairesSerializer,
)
from .models import StarlinkGestionnaires

from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin


class StarlinkGestionnairesAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkGestionnaires.objects.all().order_by("id")
    serializer_class_read = J_StarlinkGestionnairesSerializer
    serializer_class_write = I_StarlinkGestionnairesSerializer
   
    filterset_fields = [
      'user_id',
      'user_id__profil_id',
    #   'user_id__fonction_id',
    ]

    permit_list_expands = [
        "user_id",
        "user_id.profil_id",
        "user_id.fonction_id",
    ]
    search_fields = [
    'description',
    'user_id__prenom',
    'user_id__telephone',
    'user_id__email_pro',
    'user_id__profil_id__profil_descr'
  ]