
from .models import societe_societe
from asgiref.sync import sync_to_async
from mixin import DynamicExpandMixin,CustomPagination
from rest_flex_fields.views import FlexFieldsModelViewSet
from django_filters.rest_framework import DjangoFilterBackend as FB
from .serialisers import J_societe_societeSerializers,I_societe_societeSerializers
from gestionUtilisateur.modules.admin_user.serialisers import I_AdminUserSerializer2
from rest_framework.response import Response
from django.contrib.auth.hashers import make_password
from datetime import datetime
from rest_framework import status
class societe_societeAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = societe_societe.objects.all().order_by('-id')
    serializer_class_read =J_societe_societeSerializers
    serializer_class_write=I_societe_societeSerializers
    filter_backends = [FB]
    pagination_class=CustomPagination
    filterset_fields = ["pays_id","code_societe"]
    permit_list_expands = ['pays_id']
    
    def create(self, request, *args, **kwargs):
        serializer = self.serializer_class_write(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        societe = serializer.save()

        now = datetime.now()
        code_societe = f"UID{now.strftime('%d')}{now.strftime('%m')}{societe.id:04d}"

        societe.code_societe = code_societe
        societe.save()

        # création admin user
        password_hash = make_password("12345")
        data_user = {
            "log_in": societe.email,
            "nom": societe.responsable,
            "telephone": societe.telephone,
            "code_societe": code_societe,
            "password": password_hash,
            "is_active": 1,
            "profil_id": 2,
        }

        admin_serializer = I_AdminUserSerializer2(data=data_user)
        admin_serializer.is_valid(raise_exception=True)
        admin_serializer.save()

        return Response(
            {"detail": "Enregistrement effectué avec succès.", "code_societe": code_societe},
            status=201
        )