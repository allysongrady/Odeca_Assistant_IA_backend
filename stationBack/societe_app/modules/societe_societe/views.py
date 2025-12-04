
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
from rest_framework.views import APIView
from station_app.modules.station_station.models import station_station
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
        

class GetSocieteFromQuery(APIView):
    def get(self, request):
        
        code_societe = request.query_params.get("code_societe")
        if not code_societe:
            return Response(
                {"detail": "Le paramètre 'code_societe' est obligatoire."},
                status=status.HTTP_400_BAD_REQUEST
            )

        station_exists = station_station.objects.filter(code_societe=code_societe).exists()
        if not station_exists:
            return Response(
                {"detail": "Aucune station trouvée avec ce code_societe."},
                status=status.HTTP_404_NOT_FOUND
            )
            
        societe = (
            societe_societe.objects
            .filter(code_societe=code_societe)
            .values(
                *[field.name for field in societe_societe._meta.fields],
                "pays_id__id","pays_id__nom","pays_id__capitale","pays_id_code"                                   # champ joint
            )
            .first()
        )

        if not societe:
            return Response(
                {"detail": "Aucune société trouvée pour ce code_societe."},
                status=status.HTTP_404_NOT_FOUND
            )

        return Response(
            {
                "message": "Données récupérées avec succès.",
                "data": societe
            },
            status=status.HTTP_200_OK
        )
