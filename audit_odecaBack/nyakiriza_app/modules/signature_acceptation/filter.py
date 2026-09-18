import django_filters
from .models import SignatureAcceptation

class SignatureAcceptationFilter(django_filters.FilterSet):
    class Meta:
        model = SignatureAcceptation
        fields = ["fiche_id", "signature_type_id"]