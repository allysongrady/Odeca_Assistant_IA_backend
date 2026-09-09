from rest_framework import viewsets
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django.db.models import Q, Count
from django.db.models.functions import TruncDate
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import StarlinkDeclarationHistorique
from .serialisers import (
    J_StarlinkDeclarationHistoriqueSerializer,
    I_StarlinkDeclarationHistoriqueSerializer,
)

class StarlinkDeclarationHistoriqueFilter(filters.FilterSet):
    statut_id = filters.NumberFilter(help_text="Filtrer par ID de statut")
    declaration_id = filters.NumberFilter(help_text="Filtrer par ID de déclaration")
    user_id = filters.NumberFilter(help_text="Filtrer par ID d'utilisateur")
    commentaire = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par commentaire")
    date_insertion_min = filters.DateTimeFilter(field_name='date_insertion', lookup_expr='gte', help_text="Date d'insertion minimum")
    date_insertion_max = filters.DateTimeFilter(field_name='date_insertion', lookup_expr='lte', help_text="Date d'insertion maximum")
    id_min = filters.NumberFilter(field_name='id', lookup_expr='gte', help_text="ID minimum")
    id_max = filters.NumberFilter(field_name='id', lookup_expr='lte', help_text="ID maximum")
    search = filters.CharFilter(method='filter_search', help_text="Recherche globale")

    def filter_search(self, queryset, name, value):
        if value:
            return queryset.filter(
                Q(commentaire__icontains=value) |
                Q(declaration_id__sujet__icontains=value) |
                Q(statut_id__description__icontains=value) |
                Q(user_id__nom__icontains=value) |
                Q(user_id__prenom__icontains=value)
            )
        return queryset

    class Meta:
        model = StarlinkDeclarationHistorique
        fields = [
            'statut_id', 'declaration_id', 'user_id', 'commentaire',
            'date_insertion_min', 'date_insertion_max',
            'id_min', 'id_max', 'search',
        ]


class StarlinkDeclarationHistoriqueAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkDeclarationHistorique.objects.all()
    serializer_class_read = J_StarlinkDeclarationHistoriqueSerializer
    serializer_class_write = I_StarlinkDeclarationHistoriqueSerializer
    filterset_class = StarlinkDeclarationHistoriqueFilter
    search_fields = ['commentaire', 'declaration_id__sujet', 'statut_id__description', 'user_id__nom', 'user_id__prenom']
    ordering_fields = ['id', 'date_insertion', 'statut_id', 'declaration_id', 'user_id']
    ordering = ['-date_insertion']
    permit_list_expands = ['statut_id', 'declaration_id', 'user_id']

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return self.serializer_class_read
        return self.serializer_class_write

    def get_queryset(self):
        return super().get_queryset().select_related('statut_id', 'declaration_id', 'user_id')


@api_view(['GET'])
def rapport_declarations_cloturees_par_jour_agent(request):
    """
    Rapport des déclarations clôturées par jour et par agent.

    Query params :
        statut_id       (int, requis)   - ID du statut "clôturé" (ex: ?statut_id=3)
        date_min        (date, optionnel) - ex: ?date_min=2026-01-01
        date_max        (date, optionnel) - ex: ?date_max=2026-09-09
        user_id         (int, optionnel)  - filtrer par agent spécifique
        expand          (str, optionnel)  - ?expand=declaration_id pour les détails complets
    """
    from ..starlink_declaration.serialisers import J_StarlinkDeclarationSerializer

    # ── Paramètres ────────────────────────────────────────────────────────────
    statut_id        = request.query_params.get('statut_id')
    date_min         = request.query_params.get('date_min')
    date_max         = request.query_params.get('date_max')
    user_id          = request.query_params.get('user_id')
    expand_fields    = request.query_params.get('expand', '')
    expand_declaration = 'declaration_id' in expand_fields

    if not statut_id:
        return Response(
            {"error": "Le paramètre statut_id est requis (ex: ?statut_id=3)"},
            status=400
        )

    # ── Queryset de base ───────────────────────────────────────────────────────
    qs = StarlinkDeclarationHistorique.objects.filter(
        statut_id=statut_id
    ).select_related(
        'user_id',
        'declaration_id',
        'declaration_id__declaration_type_id',
        'declaration_id__declaration_statut_id',
        'declaration_id__service_id',
        'declaration_id__kit_id',
        'declaration_id__kit_id__client_id',
        'declaration_id__kit_id__type_kit',
        'declaration_id__kit_id__type_abonnement',
    )

    if date_min:
        qs = qs.filter(date_insertion__date__gte=date_min)
    if date_max:
        qs = qs.filter(date_insertion__date__lte=date_max)
    if user_id:
        qs = qs.filter(user_id=user_id)

    # ── Groupement par (date, agent) ──────────────────────────────────────────
    grouped = {}

    for item in qs.order_by('date_insertion'):
        date_key  = item.date_insertion.date().isoformat()
        agent     = item.user_id
        agent_key = agent.pk if agent else None

        key = (date_key, agent_key)

        if key not in grouped:
            grouped[key] = {
                "date": date_key,
                "agent": {
                    "id":     agent.pk       if agent else None,
                    "nom":    agent.nom       if agent else None,
                    "prenom": agent.prenom    if agent else None,
                    "email":  agent.email_pro if agent else None,
                } if agent else None,
                "nombre_declarations": 0,
                "declarations": [],
            }

        grouped[key]["nombre_declarations"] += 1

        # ── Données de la déclaration ──────────────────────────────────────
        decl = item.declaration_id

        if expand_declaration and decl:
            declaration_id_value = J_StarlinkDeclarationSerializer(
                decl,
                context={'request': request}
            ).data
        else:
            declaration_id_value = decl.id if decl else None

        grouped[key]["declarations"].append({
            "historique_id":    item.id,
            "declaration_id":   declaration_id_value,
            "code_declaration": decl.code_declaration if decl else None,
            "sujet":            decl.sujet             if decl else None,
            "type_demande": (
                decl.declaration_type_id.description
                if decl and decl.declaration_type_id else None
            ),
            "client": (
                decl.kit_id.client_id.nom
                if decl and decl.kit_id and decl.kit_id.client_id else None
            ),
            "commentaire":   item.commentaire,
            "date_cloture":  item.date_insertion.isoformat(),
        })

    # ── Réponse triée par date desc ───────────────────────────────────────────
    result = sorted(grouped.values(), key=lambda x: x["date"], reverse=True)

    return Response({
        "statut_id":      int(statut_id),
        "total_clotures": sum(r["nombre_declarations"] for r in result),
        "rapport":        result,
    })
