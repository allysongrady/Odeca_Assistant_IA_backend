from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from .models import StarlinkCanaux
from .serialisers import  *
from .filters import StarlinkClientFilter

class StarlinkCanauxAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkCanaux.objects.all().order_by("id")
    serializer_class = I_StarlinkCanauxSerializer
    serializer_class_read = StarlinkCanauxSerializer  # Utilise le serializer qui inclut code_new
    serializer_class_write = I_StarlinkCanauxSerializer   # Utilise le serializer sans code_new pour création
    filterset_class = StarlinkClientFilter
    search_fields = [
            'description', 
        ]
        
    permit_list_expands = [
            'type_canal_id',
        ]
