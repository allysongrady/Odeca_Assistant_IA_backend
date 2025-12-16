from gestionUtilisateur.utils import DynamicExpandMixin,CustomPagination
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.filters import SearchFilter as SF
from .filter import commercial_stock_inFilter
from .models import commercial_stock_in
from .serialisers import *
from rest_framework.response import Response
from rest_framework import status
from station_app.modules.commercial_stock_in_histo.models import commercial_stock_in_histo
from station_app.modules.commercial_stock_in_histo.serialisers import I_commercial_stock_in_histoSerializers




from django.db import transaction


# class commercial_stock_inAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
#     queryset = commercial_stock_in.objects.all().order_by('-id')
#     serializer_class_read = J_commercial_stock_inSerializers
#     serializer_class_write = I_commercial_stock_inSerializers
#     filter_backends = [FB, SF]
#     pagination_class = CustomPagination
#     filterset_class = commercial_stock_inFilter
#     search_fields = []

#     permit_list_expands = [
#         'boutique_id',
#         'boutique_id__type_boutique_id',
#         'produit_id',
#         'produit_id__code_barres',
#     ]


#     def create(self, request, *args, **kwargs):
#         serializer = self.serializer_class_write(data=request.data)
#         serializer.is_valid(raise_exception=True)

#         with transaction.atomic():

#             produit = serializer.validated_data["produit_id"]
#             boutique = serializer.validated_data["boutique_id"]
#             code_societe = serializer.validated_data["code_societe"]
#             qte_add = serializer.validated_data.get("quantite", 0)
#             prix_vente_new = serializer.validated_data.get("prix_vente")

#             user = serializer.validated_data.get("user_id")
#             commande = serializer.validated_data.get("commande_achat_id")

#             # 🔍 Vérifier si le stock existe déjà
#             stock = commercial_stock_in.objects.filter(
#                 produit_id=produit.id,
#                 boutique_id=boutique.id,
#                 code_societe=code_societe
#             ).first()

#             # =========================
#             # CAS 1 : STOCK EXISTE
#             # =========================
#             if stock:
#                 qte_initial = stock.quantite or 0
#                 qte_final = qte_initial + qte_add
#                 old_price = stock.prix_vente

#                 # ➕ Historique
#                 commercial_stock_in_histo.objects.create(
#                     boutique_id=boutique,
#                     produit_id=produit,
#                     qte_initial=qte_initial,
#                     qte_add=qte_add,
#                     qte_final=qte_final,
#                     prix_vente_new=prix_vente_new,
#                     prix_vente_old=old_price,
#                     code_societe=code_societe,
#                     user_id=user,
#                     commande_achat_id=commande,
#                 )

#                 # 🔄 Mise à jour du stock
#                 stock.quantite = qte_final
#                 stock.prix_vente = prix_vente_new
#                 stock.save()

#             # =========================
#             # CAS 2 : NOUVEAU STOCK
#             # =========================
#             else:
#                 qte_initial = 0
#                 qte_final = qte_add
#                 old_price = None

#                 # 🆕 1️⃣ Création du stock
#                 stock = serializer.save(quantite=qte_final)

#                 # ➕ 2️⃣ Historique (après création du stock)
#                 commercial_stock_in_histo.objects.create(
#                     boutique_id=boutique,
#                     produit_id=produit,
#                     qte_initial=qte_initial,
#                     qte_add=qte_add,
#                     qte_final=qte_final,
#                     prix_vente_new=prix_vente_new,
#                     prix_vente_old=old_price,
#                     code_societe=code_societe,
#                     user_id=user,
#                     commande_achat_id=commande,
#                 )

#         read_serializer = self.serializer_class_read(stock)
#         return Response(read_serializer.data, status=status.HTTP_201_CREATED)


class commercial_stock_inAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = commercial_stock_in.objects.all().order_by('-id')
    serializer_class_read = J_commercial_stock_inSerializers
    serializer_class_write = I_commercial_stock_inSerializers
    filter_backends = [FB, SF]
    pagination_class = CustomPagination
    filterset_class = commercial_stock_inFilter
    search_fields = []

    permit_list_expands = [
        'boutique_id',
        'boutique_id__type_boutique_id',
        'produit_id',
        'produit_id__code_barres',
    ]

    # def perform_create(self, serializer):
    #     with transaction.atomic():

    #         produit = serializer.validated_data["produit_id"]
    #         boutique = serializer.validated_data["boutique_id"]
    #         code_societe = serializer.validated_data["code_societe"]
    #         prix_vente_new = serializer.validated_data.get("prix_vente")
    #         qte_add = serializer.validated_data.get("quantite", 0)

    #         user = self.request.data.get("user_id")
    #         commande = self.request.data.get("commande_achat_id")

    #         # 🔍 Vérifier si le stock existe déjà
    #         stock = commercial_stock_in.objects.filter(
    #             produit_id=produit.id,
    #             boutique_id=boutique.id,
    #             code_societe=code_societe
    #         ).first()

    #         # =========================
    #         # CAS 1 : STOCK EXISTE
    #         # =========================
    #         if stock:
    #             qte_initial = stock.quantite or 0
    #             qte_final = qte_initial + qte_add
    #             old_price = stock.prix_vente

    #             # ➕ Historique
    #             commercial_stock_in_histo.objects.create(
    #                 boutique_id=boutique,
    #                 produit_id=produit,
    #                 qte_initial=qte_initial,
    #                 qte_add=qte_add,
    #                 qte_final=qte_final,
    #                 prix_vente_new=prix_vente_new,
    #                 prix_vente_old=old_price,
    #                 code_societe=code_societe,
    #                 user_id=user,
    #                 commande_achat_id=commande
    #             )

    #             # 🔄 Mise à jour du stock
    #             stock.quantite = qte_final
    #             stock.prix_vente = prix_vente_new
    #             stock.save()

    #             # ⚠️ IMPORTANT : informer DRF de l'objet final
    #             serializer.instance = stock

    #         # =========================
    #         # CAS 2 : NOUVEAU STOCK
    #         # =========================
    #         else:
    #             qte_initial = 0
    #             qte_final = qte_add
    #             old_price = None

    #             # 🆕 Création du stock
    #             # stock = serializer.save(quantite=qte_final)
    #             commercial_stock_in.objects.create(
    #                 boutique_id=boutique,
    #                 produit_id=produit,
    #                 quantite=qte_final,
    #                 prix_vente=prix_vente_new,
    #                 code_societe=code_societe
    #             )

     

    #             # ➕ Historique
    #             commercial_stock_in_histo.objects.create(
    #                 boutique_id=boutique,
    #                 produit_id=produit,
    #                 qte_initial=qte_initial,
    #                 qte_add=qte_add,
    #                 qte_final=qte_final,
    #                 prix_vente_new=prix_vente_new,
    #                 prix_vente_old=old_price,
    #                 code_societe=code_societe,
    #                 user_id=user,
    #                 commande_achat_id=commande
    #             )

    def perform_create(self, serializer):
        with transaction.atomic():

            produit = serializer.validated_data["produit_id"]
            boutique = serializer.validated_data["boutique_id"]
            code_societe = serializer.validated_data["code_societe"]
            prix_vente_new = serializer.validated_data.get("prix_vente")
            qte_add = serializer.validated_data.get("quantite", 0)

            # user = self.request.data.get("user_id")
            # commande = self.request.data.get("commande_achat_id")
            user = serializer.validated_data.get("user_id")
            commande = serializer.validated_data.get("commande_achat_id")


            stock = commercial_stock_in.objects.filter(
                produit_id=produit.id,
                boutique_id=boutique.id,
                code_societe=code_societe
            ).first()

            # =========================
            # CAS 1 : STOCK EXISTE
            # =========================
            if stock:
                qte_initial = stock.quantite or 0
                qte_final = qte_initial + qte_add
                old_price = stock.prix_vente

                commercial_stock_in_histo.objects.create(
                    boutique_id=boutique,
                    produit_id=produit,
                    qte_initial=qte_initial,
                    qte_add=qte_add,
                    qte_final=qte_final,
                    prix_vente_new=prix_vente_new,
                    prix_vente_old=old_price,
                    code_societe=code_societe,
                    user_id_id=user,
                    commande_achat_id_id=commande
                )

                stock.quantite = qte_final
                stock.prix_vente = prix_vente_new
                stock.save()

                serializer.instance = stock

            # =========================
            # CAS 2 : NOUVEAU STOCK
            # =========================
            else:
                qte_initial = 0
                qte_final = qte_add
                old_price = None

                stock = commercial_stock_in.objects.create(
                    boutique_id=boutique,
                    produit_id=produit,
                    quantite=qte_final,
                    prix_vente=prix_vente_new,
                    code_societe=code_societe
                )

                commercial_stock_in_histo.objects.create(
                    boutique_id=boutique,
                    produit_id=produit,
                    qte_initial=qte_initial,
                    qte_add=qte_add,
                    qte_final=qte_final,
                    prix_vente_new=prix_vente_new,
                    prix_vente_old=old_price,
                    code_societe=code_societe,
                    user_id_id=user,
                    commande_achat_id_id=commande
                )

                serializer.instance = stock


