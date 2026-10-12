from gestionUtilisateur.utils import DynamicExpandMixin
from rest_framework.viewsets import ModelViewSet
from .models import RefDecisionAcceptation
from .serialize import RefDecisionAcceptationSerializer
from .filter import RefDecisionAcceptationFilter

class RefDecisionAcceptationAPIView(DynamicExpandMixin, ModelViewSet):
    queryset = RefDecisionAcceptation.objects.all().order_by("ordre_affichage")
    serializer_class = RefDecisionAcceptationSerializer
    filterset_class = RefDecisionAcceptationFilter
    filterset_fields = ["actif"]
    permit_list_expands = []