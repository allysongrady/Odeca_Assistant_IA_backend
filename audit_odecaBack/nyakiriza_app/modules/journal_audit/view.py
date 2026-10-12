from gestionUtilisateur.utils import DynamicExpandMixin
from rest_framework.viewsets import ModelViewSet
from .models import JournalAudit
from .serialize import JournalAuditSerializer
from .filter import JournalAuditFilter

class JournalAuditAPIView(DynamicExpandMixin, ModelViewSet):
    queryset = JournalAudit.objects.select_related("fiche_id").all().order_by("-effectue_at")
    serializer_class = JournalAuditSerializer
    filterset_class = JournalAuditFilter
    filterset_fields = ["entite", "action"]
    permit_list_expands = ["fiche_id"]