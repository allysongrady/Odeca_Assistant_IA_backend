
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
    filterset_fields = ["pays_id"]
    permit_list_expands = ['pays_id']
    
    def create(self, request, *args, **kwargs):
        """
        Note : La view reste sync pour DRF, mais les opérations potentiellement async sont await via sync_to_async
        """
        try:
            serializer = self.serializer_class_write(data=request.data)
            serializer.is_valid(raise_exception=True)

            # Sauvegarder la société (sync_to_async pour éviter blocage event-loop)
            societe = sync_to_async(serializer.save)()
            societe = societe.result()  # attendre le résultat

            # Générer code société
            now = datetime.now()
            jour = now.strftime("%d")
            mois = now.strftime("%m")
            compteur = f"{societe.id:04d}"
            code_societe = f"UID{jour}{mois}{compteur}"

            # Mettre à jour la société
            societe.code_societe = code_societe
            sync_to_async(societe.save)().result()

            # Création admin user
            password_hash = sync_to_async(make_password)("12345").result()

            data_user = {
                "log_in": societe.email,
                "nom": societe.email,
                "telephone": societe.telephone,
                "code_societe": code_societe,
                "password": password_hash,
                "is_active": 1,
                "profil_id": 2,
            }

            admin_serializer = I_AdminUserSerializer2(data=data_user)
            admin_serializer.is_valid(raise_exception=True)
            sync_to_async(admin_serializer.save)().result()

            return Response(
                {
                    "detail": "Enregistrement effectué avec succès.",
                    "code_societe": code_societe
                },
                status=status.HTTP_201_CREATED
            )

        except Exception as e:
            return Response(
                {"detail": "Erreur lors de l’enregistrement", "error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    # async def create(self, request, *args, **kwargs):
    #     try:
    #         # ----------------------------
    #         # 1) Valider les données
    #         # ----------------------------
    #         serializer = self.serializer_class_write(data=request.data)
    #         await sync_to_async(serializer.is_valid)(raise_exception=True)

    #         # ----------------------------
    #         # 2) Sauvegarder la société
    #         # ----------------------------
    #         societe = await sync_to_async(serializer.save)()

    #         # ----------------------------
    #         # 3) Générer code société
    #         # ----------------------------
    #         now = datetime.now()
    #         jour = now.strftime("%d")
    #         mois = now.strftime("%m")
    #         compteur = f"{societe.id:04d}"
    #         code_societe = f"UID{jour}{mois}{compteur}"

    #         # ----------------------------
    #         # 4) Mettre à jour la société avec son code
    #         # ----------------------------
    #         societe.code_societe = code_societe
    #         await sync_to_async(societe.save)()

    #         # ----------------------------
    #         # 5) Création de l'admin user associé
    #         # ----------------------------
    #         password_hash = await sync_to_async(make_password)("12345")

    #         data_user = {
    #             "log_in": societe.email,
    #             "nom": societe.email,
    #             "telephone": societe.telephone,
    #             "code_societe": code_societe,
    #             "password": password_hash,
    #             "is_active": 1,
    #             "profil_id": 2,
    #         }

    #         admin_serializer = I_AdminUserSerializer2(data=data_user)
    #         await sync_to_async(admin_serializer.is_valid)(raise_exception=True)
    #         await sync_to_async(admin_serializer.save)()

    #         # ----------------------------
    #         # 6) Réponse finale
    #         # ----------------------------
    #         return Response(
    #             {
    #                 "detail": "Enregistrement effectué avec succès.",
    #                 "code_societe": code_societe,
                    
    #             },
    #             status=status.HTTP_201_CREATED
    #         )

    #     except Exception as e:
    #         return Response(
    #             {
    #                 "detail": "Erreur lors de l’enregistrement",
    #                 "error": str(e),
    #             },
    #             status=status.HTTP_500_INTERNAL_SERVER_ERROR
    #         )