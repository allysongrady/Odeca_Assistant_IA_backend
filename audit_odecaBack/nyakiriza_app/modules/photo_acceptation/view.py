from gestionUtilisateur.utils import DynamicExpandMixin
from rest_framework.viewsets import ModelViewSet
from .models import PhotoAcceptation
from .serialize import PhotoAcceptationSerializer
from .filter import PhotoAcceptationFilter

class PhotoAcceptationAPIView(DynamicExpandMixin, ModelViewSet):
    queryset = PhotoAcceptation.objects.select_related("fiche_id", "photo_type_id").all()
    serializer_class = PhotoAcceptationSerializer
    filterset_class = PhotoAcceptationFilter
    filterset_fields = ["fiche_id"]
    permit_list_expands = ["fiche_id", "photo_type_id"]