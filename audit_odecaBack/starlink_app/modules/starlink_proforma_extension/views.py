from .serialisers import *
from .models import StarlinkProformaExtension
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin

class StarlinkProformaExtensionAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkProformaExtension.objects.all().order_by('-id')
    serializer_class_read = J_StarlinkProformaExtensionSerializer
    serializer_class_write = I_StarlinkProformaExtensionSerializer

    filterset_fields = [
      'materiel_id',
      'id_proformat_client',
    ]

    permit_list_expands = [
        'materiel_id',
        'id_proformat_client',
    ]
    search_fields = [
      'materiel_id__description',
      'id_proformat_client__nom_client',
      'id_proformat_client__person_contact',
      'id_proformat_client__code_user',
      'id_proformat_client__adresse',
      'id_proformat_client__nif',
      'id_proformat_client__proforma_type',
      'id_proformat_client__telephone_client',
      'id_proformat_client__path_profomat',
      'id_proformat_client__reference_proforma',
      'id_proformat_client__email_client',
      'montant',
    ]