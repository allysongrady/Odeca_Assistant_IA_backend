from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter
from .models import ews_rule
from .serialisers import (
    ews_rule_read_serializer,
    insert_ews_rule_write_serializer
)
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.filters import SearchFilter, OrderingFilter


class EwsRuleViewSet(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = ews_rule.objects.all().order_by('rule_id')
    serializer_class_read = ews_rule_read_serializer
    serializer_class_write = insert_ews_rule_write_serializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    queryset = ews_rule.objects.select_related(
        "parameter_id",
        "severity_id",
        "province_id",
        "station"
    ).all().order_by("rule_id")

    filterset_fields = [
        "parameter_id",
        "severity_id",
        "province_id",
        "station",
        "enabled"
    ]

    search_fields = [
        "parameter_id__label",
        "severity_id__label"
    ]

    # def get_serializer_class(self):
    #     if self.request.method in ["GET", "HEAD"]:
    #         return ews_rule_read_serializer
    #     return insert_ews_rule_write_serializer
