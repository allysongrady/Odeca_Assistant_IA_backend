import django_filters
from .models import starlink_facture


class starlink_factureFilter(django_filters.FilterSet):
    date_insertion = django_filters.DateTimeFilter(
        field_name="date_insertion", lookup_expr="date"
    )
    date_insertion__gte = django_filters.DateTimeFilter(
        field_name="date_insertion", lookup_expr="gte"
    )
    date_insertion__lte = django_filters.DateTimeFilter(
        field_name="date_insertion", lookup_expr="lte"
    )

    date_paiement = django_filters.DateFilter(
        field_name="date_paiement", lookup_expr="exact"
    )
    date_paiement__gte = django_filters.DateFilter(
        field_name="date_paiement", lookup_expr="gte"
    )
    date_paiement__lte = django_filters.DateFilter(
        field_name="date_paiement", lookup_expr="lte"
    )

    date_notification = django_filters.DateFilter(
        field_name="date_notification", lookup_expr="exact"
    )
    date_notification__gte = django_filters.DateFilter(
        field_name="date_notification", lookup_expr="gte"
    )
    date_notification__lte = django_filters.DateFilter(
        field_name="date_notification", lookup_expr="lte"
    )

    date_echeance = django_filters.DateFilter(
        field_name="date_echeance", lookup_expr="exact"
    )
    date_echeance__gte = django_filters.DateFilter(
        field_name="date_echeance", lookup_expr="gte"
    )
    date_echeance__lte = django_filters.DateFilter(
        field_name="date_echeance", lookup_expr="lte"
    )

    # Filter for code_client field
    code_client = django_filters.CharFilter(
        field_name="code_client", lookup_expr="icontains"
    )

    # Filtre sur le statut_abonnement du kit abonnement lié
    # 1 = Payé en avance, 2 = Sponsor
    statut_abonnement = django_filters.NumberFilter(
        field_name="abonnement_id__statut_abonnement", lookup_expr="exact"
    )

    class Meta:
        model = starlink_facture
        # "statut_abonnement" est déclaré explicitement ci-dessus (champ traversant),
        # ne pas le mettre dans fields sinon django-filters tente de le résoudre
        # comme un champ direct du modèle et lève un TypeError.
        fields = ["client_id", "abonnement_id", "statut_id", "type_facture_id", "echeance_id", "site_id", "num_facture", "code_client"]
