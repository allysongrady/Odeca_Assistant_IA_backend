from django.shortcuts import render

# Create your views here.
from cafe_app.utils import CustomPagination
from rest_flex_fields.views import FlexFieldsModelViewSet

from .models import Equipement, StatutEquipement, TypeEquipement
from starlink_app.modules.starlink_type_mouvement.models import starlink_type_mouvement
from starlink_app.modules.starlink_type_mouvement.serialisers import (
    I_starlink_type_mouvementSerializer,
)
from .serialisers import (
    EquipementSerializer,
    StatutEquipementSerializer,
    TypeEquipementSerializer,
)


class TypeMouvementAPIView(FlexFieldsModelViewSet):
    queryset = starlink_type_mouvement.objects.all().order_by("id")
    serializer_class = I_starlink_type_mouvementSerializer
    pagination_class = CustomPagination
    search_fields = ("code", "label", "description")
    ordering_fields = ("id", "code", "label")


class TypeEquipementAPIView(FlexFieldsModelViewSet):
    queryset = TypeEquipement.objects.all().order_by("description")
    serializer_class = TypeEquipementSerializer
    pagination_class = CustomPagination
    search_fields = ("code", "description")
    ordering_fields = ("id", "code", "description")


class StatutEquipementAPIView(FlexFieldsModelViewSet):
    queryset = StatutEquipement.objects.all().order_by("id")
    serializer_class = StatutEquipementSerializer
    pagination_class = CustomPagination
    search_fields = ("libelle",)
    ordering_fields = ("id", "libelle")


class EquipementAPIView(FlexFieldsModelViewSet):
    queryset = Equipement.objects.select_related("type_equipement", "statut").all().order_by("id")
    serializer_class = EquipementSerializer
    pagination_class = CustomPagination
    filterset_fields = ("type_equipement", "statut", "entrepot_id", "projet_id")
    search_fields = ("numero_serie", "device_id", "numero_kit", "ligne_service")
    ordering_fields = (
        "id",
        "type_equipement",
        "statut",
        "numero_serie",
        "device_id",
        "numero_kit",
        "ligne_service",
        "date_fin_garantie",
        "date_creation",
        "date_modification",
    )
