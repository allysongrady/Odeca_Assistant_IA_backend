from gestionUtilisateur.utils import DynamicExpandMixin,CustomPagination
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.filters import SearchFilter as SF
from .filter import commercial_commande_achatFilter
from .models import commercial_commande_achat
from .serialisers import *
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from station_app.modules.commercial_commande_achat_produit.serialisers import *
from station_app.modules.commercial_commande_achat_depense.serialisers import *

class commercial_commande_achatAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = commercial_commande_achat.objects.all().order_by('-id')
    serializer_class_read = J_commercial_commande_achatSerializers 
    serializer_class_write = I_commercial_commande_achatSerializers 
    filter_backends = [FB,SF]
    pagination_class=CustomPagination 
    filterset_class=commercial_commande_achatFilter
    search_fields = [

    'num_ref',
    'code_societe',
    ]
    
    permit_list_expands = [      
    'fournisseur_id',
    'fournisseur_id.produit_id', 
    'fournisseur_id.type_fournisseur_id', 

]
   

from django.db import transaction

@api_view(['POST'])
def first_case_commande_achat(request):
    try:
        payload = request.data

        with transaction.atomic():

            # 1. Create COMMANDE ACHAT
            commande_data = {
                "fournisseur_id": payload.get("fournisseur_id"),
                "num_ref": payload.get("ref_document"),   # mapping ref_document → num_ref
                "type_commande": payload.get("type_commande"),
                "taux_change": payload.get("taux_change"),
                "code_societe": payload.get("code_societe"),
                "date_commande": payload.get("date_commande"),
            }

            commande_ser = I_commercial_commande_achatSerializers(data=commande_data)
            commande_ser.is_valid(raise_exception=True)
            commande = commande_ser.save()  # <-- RETURNED INSTANCE


            # 2. Insert PRODUITS
            produits = payload.get("produits", [])
            for prod in produits:
                produit_data = {
                    "commande_achat_id": commande.id,
                    "produit_id": prod["produit_id"],
                    "qte_achat": prod["qte_achat"],
                    "pu_achat": prod["pu_achat"],
                }

                prod_ser = I_commercial_commande_achat_produitSerializers(data=produit_data)
                prod_ser.is_valid(raise_exception=True)
                prod_ser.save()


            # 3. Insert DEPENSES
            depenses = payload.get("depenses", [])
            for dep in depenses:
                depense_data = {
                    "commande_achat_id": commande.id,
                    "type_depense_id": dep["type_depense_id"],
                    "devise_id": dep["devise_id"],
                    "montant": dep["montant"],
                }

                dep_ser = I_commercial_commande_achat_depenseSerializers(data=depense_data)
                dep_ser.is_valid(raise_exception=True)
                dep_ser.save()


        return Response(
            {
                "status": True,
                "message": "Commande enregistrée avec succès",
                "commande_id": commande.id
            },
            status=201
        )

    except Exception as e:
        return Response({"status": False, "error": str(e)}, status=400)

   