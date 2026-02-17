"""
Author : franssen <franssen@mediabox.bi>
description : Viewset pour meteo_alert_decisions (CRUD simple)
date : 2026-02-17
"""
from requests import Response
from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination, DynamicExpandMixin

from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import MeteoAlertDecision
from .serializers import InsertMeteoAlertDecisionSerializer, MeteoAlertDecisionSerializer


class MeteoAlertDecisionAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoAlertDecision.objects.all().order_by("-id")
    serializer_class_read = MeteoAlertDecisionSerializer
    serializer_class_write = InsertMeteoAlertDecisionSerializer

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = [
        "acteur_id",
        "user_id",
        "alert_id",
        "meteo_status_action_id",
        "created_at",
    ]

    permit_list_expands = [
        "acteur_id",
        "acteur_id.type_acteur_id",
        "acteur_id.province_id",
        "acteur_id.commune_id",
        "acteur_id.zone_id",
        "acteur_id.colline_id",
        "user_id",
        "user_id.profil_id",
        "user_id.fonction_id",
        "alert_id",
        "meteo_status_action_id",
    ]

    search_fields = [
        "comment",
        "acteur_id__nom",
        "acteur_id__email",
        "acteur_id__telephone",
        "acteur_id__organisation",
        "acteur_id__type_acteur_id__label",
        "acteur_id__province_id__PROVINCE_NAME",
        "acteur_id__commune_id__COMMUNE_NAME",
        "acteur_id__zone_id__ZONE_NAME",
        "acteur_id__colline_id__COLLINE_NAME",
        "user_id__nom",
        "user_id__prenom",
        "user_id__log_in",
        "user_id__telephone",
        "user_id__email_pro",
        "alert_id__code",
        "alert_id__label",
        "alert_id__description",
        "meteo_status_action_id__label",
    ]

    ordering_fields = ["id", "created_at"]
    ordering = ["-id"]

    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update"]:
            return self.serializer_class_write
        return self.serializer_class_read
    
    # @action(detail=False, methods=["POST"], url_path="bulk_create")
    # def bulk_create(self, request):
    #     serializer = self.serializer_class_write(data=request.data, many=True)
    #     serializer.is_valid(raise_exception=True)
    #     self.perform_bulk_create(serializer)
    #     return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    # lors de la si le meteo_status_action_id = 