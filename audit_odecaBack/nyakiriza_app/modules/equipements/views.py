from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from .serialisers import J_equipementsSerializer, I_equipementsSerializer
from .models import equipements
from .filters import equipementsFilter


class equipementsAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = equipements.objects.select_related(
        'type_equipement_id',
        'statut_id',
        'entrepot_id',
        'projet_id',
        'categorie_id',
    ).all().order_by('-date_creation')
    serializer_class_read = J_equipementsSerializer
    serializer_class_write = I_equipementsSerializer
    filterset_class = equipementsFilter

    def get_queryset(self):
        expand_param = self.request.query_params.get("expand", "")
        if "categorie_kit_id" in expand_param.split(","):
            normalized_expand = ",".join(
                "categorie_id" if expand.strip() == "categorie_kit_id" else expand
                for expand in expand_param.split(",")
            )
            query_params = self.request._request.GET.copy()
            query_params["expand"] = normalized_expand
            self.request._request.GET = query_params

        return super().get_queryset()

    filterset_fields = [
        'type_equipement_id',
        'statut_id',
        'entrepot_id',
        'projet_id',
        'entrepot_id__province_id',
        'entrepot_id__commune_id',
        'projet_id__client_id',
        'projet_id__bailleur_id',
    ]

    permit_list_expands = [
        "type_equipement_id",
        "statut_id",
        "entrepot_id",
        "projet_id",
        "categorie_id",
        "entrepot_id.province_id",
        "entrepot_id.commune_id",
        "projet_id.client_id",
        "projet_id.bailleur_id",
    ]
