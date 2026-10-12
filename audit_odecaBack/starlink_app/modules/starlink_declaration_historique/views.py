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


# ─────────────────────────────────────────────────────────────────────────────
# Helpers
# ─────────────────────────────────────────────────────────────────────────────

def _parse_int_param(value, name):
    """Retourne (int_value, error_response_or_None)."""
    if value is None:
        return None, None
    try:
        return int(value), None
    except (ValueError, TypeError):
        return None, Response(
            {"error": f"Paramètre '{name}' invalide : '{value}' n'est pas un entier."},
            status=400
        )


def _parse_date_param(value, name):
    """Retourne (date_str, error_response_or_None). Valide le format YYYY-MM-DD."""
    if value is None:
        return None, None
    from django.utils.dateparse import parse_date
    if parse_date(value) is None:
        return None, Response(
            {"error": f"Paramètre '{name}' invalide : '{value}'. Format attendu : YYYY-MM-DD."},
            status=400
        )
    return value, None


def _build_agent_info(user):
    """Construit le bloc agent à partir d'un objet admin_user_new."""
    if user is None:
        return None
    nom       = user.nom    or ""
    prenom    = user.prenom or ""
    nom_complet = f"{nom} {prenom}".strip() if prenom else nom.strip()
    return {
        "id":          user.pk,
        "nom_complet": nom_complet,
        "email":       user.email_pro,
        "fonction_id": user.fonction_id_id,
    }


# ─────────────────────────────────────────────────────────────────────────────
# Endpoint rapport
# ─────────────────────────────────────────────────────────────────────────────

@api_view(['GET'])
def rapport_declarations_cloturees_par_jour_agent(request):
    """
    Rapport de performance des agents ayant clôturé des déclarations.

    Paramètres :
        statut_id  (int,  requis)   - ID du statut "clôturé"
        date_min   (date, optionnel)- YYYY-MM-DD  date de clôture minimale
        date_max   (date, optionnel)- YYYY-MM-DD  date de clôture maximale
        user_id    (int,  optionnel)- filtrer par agent
        expand     (str,  optionnel)- ?expand=declarations  pour les détails
    """
    from ..starlink_declaration.serialisers import J_StarlinkDeclarationSerializer

    # ── Validation des paramètres ─────────────────────────────────────────────
    statut_id_raw = request.query_params.get('statut_id')
    if not statut_id_raw:
        return Response(
            {"error": "Le paramètre 'statut_id' est requis (ex: ?statut_id=3)"},
            status=400
        )

    statut_id, err = _parse_int_param(statut_id_raw, 'statut_id')
    if err:
        return err

    user_id_filter, err = _parse_int_param(request.query_params.get('user_id'), 'user_id')
    if err:
        return err

    # fonction_id accepte une valeur unique ou une liste : ?fonction_id=3,4,5,6
    fonction_id_raw = request.query_params.get('fonction_id')
    fonction_ids = []
    if fonction_id_raw:
        for part in fonction_id_raw.split(','):
            val, err = _parse_int_param(part.strip(), 'fonction_id')
            if err:
                return err
            if val is not None:
                fonction_ids.append(val)

    date_min, err = _parse_date_param(request.query_params.get('date_min'), 'date_min')
    if err:
        return err

    date_max, err = _parse_date_param(request.query_params.get('date_max'), 'date_max')
    if err:
        return err

    # ── Filtre par mois : ?mois=8&annee=2026 ─────────────────────────────────
    mois_raw  = request.query_params.get('mois')
    annee_raw = request.query_params.get('annee')

    if mois_raw or annee_raw:
        import calendar
        from datetime import date as _date

        mois, err = _parse_int_param(mois_raw, 'mois')
        if err:
            return err
        annee, err = _parse_int_param(annee_raw, 'annee')
        if err:
            return err

        # Si un seul des deux est fourni, utiliser l'année/mois courant pour l'autre
        today = _date.today()
        if mois is None:
            mois = today.month
        if annee is None:
            annee = today.year

        if not (1 <= mois <= 12):
            return Response(
                {"error": f"Paramètre 'mois' invalide : '{mois}'. Valeur attendue entre 1 et 12."},
                status=400
            )

        dernier_jour = calendar.monthrange(annee, mois)[1]
        # Priorité : date_min/date_max explicites écrasent le filtre mois
        if date_min is None:
            date_min = f"{annee}-{mois:02d}-01"
        if date_max is None:
            date_max = f"{annee}-{mois:02d}-{dernier_jour}"

    if date_min and date_max and date_min > date_max:
        return Response(
            {"error": "date_min ne peut pas être supérieure à date_max."},
            status=400
        )

    expand_declarations = 'declarations' in request.query_params.get('expand', '')

    # ── Queryset filtré ───────────────────────────────────────────────────────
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
    if user_id_filter:
        qs = qs.filter(user_id=user_id_filter)
    if fonction_ids:
        qs = qs.filter(user_id__fonction_id__in=fonction_ids)

    items = list(qs.order_by('-date_insertion'))

    # ── Résultat vide ─────────────────────────────────────────────────────────
    if not items:
        return Response({
            "statut_id":     statut_id,
            "total_clotures": 0,
            "total_agents":   0,
            "date_min":       date_min,
            "date_max":       date_max,
            "agents":         [],
            "rapport":        [],
        })

    # ── Construction des structures en une seule passe ────────────────────────
    # agents_map  : { user_pk -> { agent_info, jours: {date: count}, declarations: [] } }
    # rapport_map : { date   -> { agents_map: { user_pk -> { agent_info, declarations: [] } } } }

    agents_map  = {}
    rapport_map = {}

    for item in items:
        date_key  = item.date_insertion.date().isoformat()
        agent     = item.user_id
        agent_key = agent.pk if agent else 0  # 0 = inconnu

        # ── Détail de la déclaration ──────────────────────────────────────
        decl = item.declaration_id

        if expand_declarations and decl:
            declaration_id_value = J_StarlinkDeclarationSerializer(
                decl, context={'request': request}
            ).data
        else:
            declaration_id_value = decl.id if decl else None

        decl_entry = {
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
            "commentaire":  item.commentaire,
            "date_cloture": item.date_insertion.isoformat(),
        }

        agent_info = _build_agent_info(agent)

        # ── agents_map ────────────────────────────────────────────────────
        if agent_key not in agents_map:
            agents_map[agent_key] = {
                "agent_id":       agent_info["id"]          if agent_info else None,
                "nom_complet":    agent_info["nom_complet"] if agent_info else "Inconnu",
                "email":          agent_info["email"]       if agent_info else None,
                "fonction_id":    agent_info["fonction_id"] if agent_info else None,
                "total_clotures": 0,
                "jours":          {},
                "declarations":   [],
            }

        agents_map[agent_key]["total_clotures"] += 1
        agents_map[agent_key]["jours"][date_key] = (
            agents_map[agent_key]["jours"].get(date_key, 0) + 1
        )
        if expand_declarations:
            agents_map[agent_key]["declarations"].append(decl_entry)

        # ── rapport_map ───────────────────────────────────────────────────
        if date_key not in rapport_map:
            rapport_map[date_key] = {}

        if agent_key not in rapport_map[date_key]:
            rapport_map[date_key][agent_key] = {
                "agent_id":            agent_info["id"]          if agent_info else None,
                "nom_complet":         agent_info["nom_complet"] if agent_info else "Inconnu",
                "email":               agent_info["email"]       if agent_info else None,
                "fonction_id":         agent_info["fonction_id"] if agent_info else None,
                "nombre_declarations": 0,
                "declarations":        [],
            }

        rapport_map[date_key][agent_key]["nombre_declarations"] += 1
        if expand_declarations:
            rapport_map[date_key][agent_key]["declarations"].append(decl_entry)

    # ── Sérialisation finale : agents ─────────────────────────────────────────
    agents_result = []
    for agent_data in sorted(
        agents_map.values(),
        key=lambda x: x["total_clotures"],
        reverse=True
    ):
        agent_out = {
            "agent_id":       agent_data["agent_id"],
            "nom_complet":    agent_data["nom_complet"],
            "email":          agent_data["email"],
            "fonction_id":    agent_data["fonction_id"],
            "total_clotures": agent_data["total_clotures"],
            "jours_actifs":   len(agent_data["jours"]),
            "details": sorted(
                [{"date": d, "nombre": n} for d, n in agent_data["jours"].items()],
                key=lambda x: x["date"],
                reverse=True,
            ),
        }
        if expand_declarations:
            agent_out["declarations"] = agent_data["declarations"]
        agents_result.append(agent_out)

    # ── Sérialisation finale : rapport par jour ───────────────────────────────
    rapport_result = []
    for date_key in sorted(rapport_map.keys(), reverse=True):
        agents_du_jour = []
        for agent_data in rapport_map[date_key].values():
            entry = {
                "agent_id":            agent_data["agent_id"],
                "nom_complet":         agent_data["nom_complet"],
                "email":               agent_data["email"],
                "fonction_id":         agent_data["fonction_id"],
                "nombre_declarations": agent_data["nombre_declarations"],
            }
            if expand_declarations:
                entry["declarations"] = agent_data["declarations"]
            agents_du_jour.append(entry)

        rapport_result.append({
            "date":   date_key,
            "agents": agents_du_jour,
        })

    return Response({
        "statut_id":      statut_id,
        "total_clotures": len(items),
        "total_agents":   len(agents_map),
        "date_min":       date_min,
        "date_max":       date_max,
        "agents":         agents_result,
        "rapport":        rapport_result,
    })
