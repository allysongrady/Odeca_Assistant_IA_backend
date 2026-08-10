from cafe_app.utils import CustomPagination
from rest_flex_fields.views import FlexFieldsModelViewSet

from .models import Stock
from .serialisers import StockSerializer
from .filters import StockFilter


class StockAPIView(FlexFieldsModelViewSet):
    queryset = Stock.objects.select_related("type_equipement_id").all().order_by("stock_id")
    serializer_class = StockSerializer
    pagination_class = CustomPagination
    filterset_class = StockFilter
    ordering_fields = ("stock_id", "type_equipement_id", "quantite", "created_at")
    permit_list_expands = ["type_equipement_id"]
