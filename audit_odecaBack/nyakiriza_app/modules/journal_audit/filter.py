import django_filters
from .models import JournalAudit

class JournalAuditFilter(django_filters.FilterSet):
    class Meta:
        model = JournalAudit
        fields = ["entite", "action", "fiche_id"]