
from .models import societe_societe
from asgiref.sync import sync_to_async
from mixin import DynamicExpandMixin,CustomPagination
from rest_flex_fields.views import FlexFieldsModelViewSet
from django_filters.rest_framework import DjangoFilterBackend as FB
from .serialisers import J_societe_societeSerializers,I_societe_societeSerializers
from gestionUtilisateur.modules.admin_user.serialisers import I_AdminUserSerializer2
from rest_framework.response import Response
from django.contrib.auth.hashers import make_password
class societe_societeAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = societe_societe.objects.all().order_by('-id')
    serializer_class_read =J_societe_societeSerializers
    serializer_class_write=I_societe_societeSerializers
    filter_backends = [FB]
    pagination_class=CustomPagination
    filterset_fields = ["pays_id"]
    permit_list_expands = ['pays_id']
    
    async def perform_create(self, serializer):
        societe = await sync_to_async(serializer.save)()
        password_hash = await sync_to_async(make_password)("12345")

        data_user = {
            "log_in": societe.email,
            "nom": societe.email,
            "telephone": societe.telephone,
            "code_societe": societe.code_societe,
            "password": password_hash,
            "is_active": 1,
            "profil_id": 2,
        }

        admin_serializer = I_AdminUserSerializer2(data=data_user)

        # Validation et sauvegarde async
        await sync_to_async(admin_serializer.is_valid)(raise_exception=True)
        await sync_to_async(admin_serializer.save)()

        # Réponse finale
        return Response({"detail": "enregistrement effectué avec succès."}, status=201)