# views.py
from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoDiffusionAlert
from .serializers import MeteoDiffusionAlertSerializer, insertMeteoDiffusionAlertSerializers
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter


class MeteoDiffusionAlertAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoDiffusionAlert.objects.all().order_by("-date_created")
    serializer_class_read = MeteoDiffusionAlertSerializer
    serializer_class_write = insertMeteoDiffusionAlertSerializers

    filter_backends = [DjangoFilterBackend, SearchFilter]
    pagination_class = CustomPagination

    filterset_fields = [
        'alert_id',
        'canal_id',
        'user_id',
        'user_id__profil_id',
        'user_id__fonction_id',
    ]
    permit_list_expands = [
        'alert_id',
        'canal_id',
        'user_id',
        'user_id.profil_id',
        'user_id.fonction_id',
    ]
    search_fields = [
        'alert_id__code',
        'alert_id__label',
        'canal_id__canal_nom',
        'user_id__log_in',
        'user_id__password',
        'user_id__prenom',
        'user_id__telephone',
        'user_id__email_pro',
        'user_id__profil_id__profil_descr',
        'user_id__profil_id__code_societe',
        'user_id__fonction_id__description',
        'user_id__fonction_id__code_societe',
        'user_id__code_societe',
        'user_id__color',
    ]