from gestionUtilisateur.utils import DynamicExpandMixin
from rest_framework.viewsets import ModelViewSet
from .models import SynchronisationOdk
from .serialize import SynchronisationOdkSerializer
from .filter import SynchronisationOdkFilter

class SynchronisationOdkAPIView(DynamicExpandMixin, ModelViewSet):
    queryset = SynchronisationOdk.objects.select_related("fiche_id").all().order_by("-recu_at")
    serializer_class = SynchronisationOdkSerializer
    filterset_class = SynchronisationOdkFilter
    filterset_fields = ["formulaire_id", "fiche_id"]
    permit_list_expands = ["fiche_id"]