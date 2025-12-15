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

# class commercial_stock_inAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
#     queryset = commercial_stock_in.objects.all().order_by('-id')
#     serializer_class_read = J_commercial_stock_inSerializers 
#     serializer_class_write = I_commercial_stock_inSerializers 
#     filter_backends = [FB,SF]
#     pagination_class=CustomPagination 
#     filterset_class=commercial_stock_inFilter
#     search_fields = []
#     permit_list_expands = [
#     'boutique_id',
#     'boutique_id__type_boutique_id',
#     'produit_id',
# ]
    
#     def create(self, request, *args, **kwargs):
#         serializer = self.serializer_class_write(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         stock = serializer.save()

#         old_price = None
#         last_stock = commercial_stock_in.objects.filter(
#             produit_id=request.data.get("produit_id"),
#             boutique_id=request.data.get("boutique_id"),
#             code_societe=request.data.get("code_societe")
#         ).exclude(id=stock.id).order_by('-id').first()

#         if last_stock:
#             old_price = last_stock.prix_vente

#         # Quantité initiale
#         qte_init = 0
#         last_histo = commercial_stock_in_histo.objects.filter(
#             produit_id=request.data.get("produit_id"),
#             code_societe=request.data.get("code_societe"),
#             boutique_id=request.data.get("boutique_id")
#         ).order_by('-id').first()

#         if last_histo:
#             qte_init = last_histo.qte_final

#         qte_final = (qte_init or 0) + (stock.quantite or 0)

#         data = {
#             "boutique_id": request.data.get("boutique_id"),
#             "produit_id": request.data.get("produit_id"),
#             "qte_initial": qte_init,
#             "qte_add": stock.quantite,
#             "qte_final": qte_final,
#             "prix_vente_new": stock.prix_vente,
#             "prix_vente_old": old_price,
#             "code_societe": request.data.get("code_societe"),
#             "user_id": request.data.get("user_id"),
#             "commande_achat_id": request.data.get("commande_achat_id"),
#         }

#         serializer_histo = I_commercial_stock_in_histoSerializers(data=data)
#         serializer_histo.is_valid(raise_exception=True)
#         serializer_histo.save()
        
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
    ]

    def perform_create(self, serializer):
        # 🔹 Sauvegarde principale
        stock = serializer.save()

        # 🔹 Ancien prix
        last_stock = commercial_stock_in.objects.filter(
            produit_id=stock.produit_id_id,
            boutique_id=stock.boutique_id_id,
            code_societe=stock.code_societe
        ).exclude(id=stock.id).order_by('-id').first()

        old_price = last_stock.prix_vente if last_stock else None

        # 🔹 Quantité initiale
        last_histo = commercial_stock_in_histo.objects.filter(
            produit_id=stock.produit_id_id,
            boutique_id=stock.boutique_id_id,
            code_societe=stock.code_societe
        ).order_by('-id').first()

        qte_init = last_histo.qte_final if last_histo else 0
        qte_final = qte_init + (stock.quantite or 0)

        # 🔹 Création historique
        commercial_stock_in_histo.objects.create(
            boutique_id_id=stock.boutique_id_id,
            produit_id_id=stock.produit_id_id,
            qte_initial=qte_init,
            qte_add=stock.quantite,
            qte_final=qte_final,
            prix_vente_new=stock.prix_vente,
            prix_vente_old=old_price,
            code_societe=stock.code_societe,
            user_id_id=stock.user_id_id,
            commande_achat_id_id=stock.commande_achat_id_id
        )

