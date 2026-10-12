from gestionUtilisateur.utils import DynamicExpandMixin
from rest_framework.viewsets import ModelViewSet
from .models import SignatureAcceptation
from .serialize import SignatureAcceptationSerializer
from .filter import SignatureAcceptationFilter

class SignatureAcceptationAPIView(DynamicExpandMixin, ModelViewSet):
    queryset = SignatureAcceptation.objects.select_related("fiche_id", "signature_type_id").all()
    serializer_class = SignatureAcceptationSerializer
    filterset_class = SignatureAcceptationFilter
    filterset_fields = ["fiche_id"]
    permit_list_expands = ["fiche_id", "signature_type_id"]