from cafe_app.utils import CustomPagination
from django.conf import settings
from django.db import transaction
from rest_framework import serializers, status
from rest_framework.response import Response
from rest_flex_fields.views import FlexFieldsModelViewSet

from starlink_app.services.ebms_client import EBMSError, send_stock_movement_to_ebms

from .models import Stock
from .serialisers import StockSerializer
from .filters import StockFilter


def get_ebms_payload_override(request):
    ebms_payload = request.data.get("ebms_payload")
    if isinstance(ebms_payload, str):
        import json

        try:
            return json.loads(ebms_payload)
        except json.JSONDecodeError:
            raise serializers.ValidationError({"ebms_payload": "Format JSON invalide."})
    return ebms_payload


def get_adjustment_movement_type(quantity_diff):
    if quantity_diff > 0:
        return settings.EBMS_STOCK_ADJUSTMENT_ENTRY_TYPE
    return settings.EBMS_STOCK_ADJUSTMENT_EXIT_TYPE


class StockAPIView(FlexFieldsModelViewSet):
    queryset = Stock.objects.select_related("type_equipement_id").all().order_by("stock_id")
    serializer_class = StockSerializer
    pagination_class = CustomPagination
    filterset_class = StockFilter
    ordering_fields = ("stock_id", "type_equipement_id", "quantite", "created_at")
    permit_list_expands = ["type_equipement_id"]

    @transaction.atomic
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        quantity = serializer.validated_data.get("quantite") or 0
        ebms_result = None
        if quantity:
            try:
                ebms_result = send_stock_movement_to_ebms(
                    type_equipement=serializer.validated_data["type_equipement_id"],
                    quantity=quantity,
                    movement_type=get_adjustment_movement_type(quantity),
                    description="Creation stock Nyakiriza",
                    payload_override=get_ebms_payload_override(request),
                )
            except EBMSError as exc:
                transaction.set_rollback(True)
                return Response(
                    {
                        "error": "La communication eBMS stock a echoue",
                        "details": str(exc),
                    },
                    status=status.HTTP_502_BAD_GATEWAY,
                )

        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        data = dict(serializer.data)
        data["ebms"] = ebms_result
        return Response(data, status=status.HTTP_201_CREATED, headers=headers)

    @transaction.atomic
    def update(self, request, *args, **kwargs):
        partial = kwargs.pop("partial", False)
        instance = self.get_object()
        old_quantity = instance.quantite or 0

        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)

        new_quantity = serializer.validated_data.get("quantite", old_quantity) or 0
        quantity_diff = new_quantity - old_quantity
        type_equipement = serializer.validated_data.get(
            "type_equipement_id",
            instance.type_equipement_id,
        )

        ebms_result = None
        if quantity_diff:
            try:
                ebms_result = send_stock_movement_to_ebms(
                    type_equipement=type_equipement,
                    quantity=quantity_diff,
                    movement_type=get_adjustment_movement_type(quantity_diff),
                    description="Ajustement stock Nyakiriza",
                    invoice_ref=str(instance.stock_id),
                    payload_override=get_ebms_payload_override(request),
                )
            except EBMSError as exc:
                transaction.set_rollback(True)
                return Response(
                    {
                        "error": "La communication eBMS stock a echoue",
                        "details": str(exc),
                    },
                    status=status.HTTP_502_BAD_GATEWAY,
                )

        self.perform_update(serializer)
        data = dict(serializer.data)
        data["ebms"] = ebms_result
        return Response(data)
