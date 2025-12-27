from gestionUtilisateur.utils import DynamicExpandMixin
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filter import commercial_commande_achatFilter
from .models import commercial_commande_achat
from .serialisers import *
from django.db import transaction
from rest_framework.decorators import api_view
from rest_framework.response import Response
from station_app.modules.commercial_commande_achat_produit.serialisers import *
from station_app.modules.commercial_commande_achat_depense.serialisers import *

class commercial_commande_achatAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = commercial_commande_achat.objects.all().order_by('-id')
    serializer_class_read = J_commercial_commande_achatSerializers 
    serializer_class_write = I_commercial_commande_achatSerializers 
    filterset_class=commercial_commande_achatFilter
    search_fields = ['num_ref','code_societe']
    
    permit_list_expands = [      
    'fournisseur_id',
    'fournisseur_id.produit_id', 
    'fournisseur_id.type_fournisseur_id', 

]
   

@api_view(['POST'])
def first_case_commande_achat(request):
    try:
        payload = request.data
        case_condition = payload.get("case_condition")

        # Validate case_condition
        if not case_condition:
            return Response({"status": False, "error": "case_condition is required"}, status=400)

        if case_condition not in [1, 2, 3]:
            return Response({"status": False, "error": "Invalid case_condition"}, status=400)

        case_condition = int(case_condition)

        with transaction.atomic():

            # ▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬
            # CASE 1 → CREATE COMMANDE + PRODUITS + DEPENSES
            # ▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬
            if case_condition == 1:

                commande_data = {
                    "fournisseur_id": payload.get("fournisseur_id"),
                    "num_ref": payload.get("ref_document"),
                    "type_commande": payload.get("type_commande"),
                    "taux_change": payload.get("taux_change"),
                    "code_societe": payload.get("code_societe"),
                    "date_commande": payload.get("date_commande"),
                }

                commande_ser = I_commercial_commande_achatSerializers(data=commande_data)
                commande_ser.is_valid(raise_exception=True)
                commande = commande_ser.save()  # Instance created


                # -------------------------
                # PRODUITS
                # -------------------------
                for prod in payload.get("produits", []):
                    produit_data = {
                        "commande_achat_id": commande.id,      # FIXED
                        "produit_id": prod["produit_id"],
                        "qte_achat": prod["qte_achat"],
                        "pu_achat": prod["pu_achat"],
                        "pu_achat_depense":prod["pu_achat_depense"],
                        "pu_achat_depense_description":prod["pu_achat_depense_description"],
                    }
                    prod_ser = I_commercial_commande_achat_produitSerializers(data=produit_data)
                    prod_ser.is_valid(raise_exception=True)
                    prod_ser.save()


                # -------------------------
                # DEPENSES
                # -------------------------
                for dep in payload.get("depenses", []):
                    depense_data = {
                        "commande_achat_id": commande.id,      # FIXED
                        "type_depense_id": dep["type_depense_id"],
                        "devise_id": dep["devise_id"],
                        "montant": dep["montant"],
                    }
                    dep_ser = I_commercial_commande_achat_depenseSerializers(data=depense_data)
                    dep_ser.is_valid(raise_exception=True)
                    dep_ser.save()

                return Response({
                    "status": True,
                    "message": "Commande créée avec succès",
                    "commande_id": commande.id
                }, status=201)

            # ▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬
            # CASE 2 → ADD ONLY PRODUITS
            # ▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬
            elif case_condition == 2:

                commande_achat_id = payload.get("commande_achat_id")
                if not commande_achat_id:
                    return Response({"status": False, "error": "commande_achat_id is required"}, status=400)

                for prod in payload.get("produits", []):
                    produit_data = {
                        "commande_achat_id": int(commande_achat_id),   # FIXED
                        "produit_id": int(prod["produit_id"]),
                        "qte_achat": prod["qte_achat"],
                        "pu_achat": prod["pu_achat"],
                        "pu_achat_depense":prod["pu_achat_depense"],
                        "pu_achat_depense_description":prod["pu_achat_depense_description"],
                    }

              
                    prod_ser = I_commercial_commande_achat_produitSerializers(data=produit_data)
                    prod_ser.is_valid(raise_exception=True)
                    prod_ser.save()

                return Response({
                    "status": True,
                    "message": "Produits ajoutés avec succès",
                    "commande_achat_id": commande_achat_id
                }, status=201)

            # ▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬
            # CASE 3 → ADD ONLY DEPENSES

            # ▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬
            elif case_condition == 3:

                commande_achat_id = payload.get("commande_achat_id")
                if not commande_achat_id:
                    return Response({"status": False, "error": "commande_achat_id is required"}, status=400)

                for dep in payload.get("depenses", []):
                    depense_data = {
                        "commande_achat_id": int(commande_achat_id),   # FIXED
                        "type_depense_id": int(dep["type_depense_id"]),
                        "devise_id": int(dep["devise_id"]),
                        "montant": float(dep["montant"]),
                    }
                    dep_ser = I_commercial_commande_achat_depenseSerializers(data=depense_data)
                    dep_ser.is_valid(raise_exception=True)
                    dep_ser.save()

                return Response({
                    "status": True,
                    "message": "Dépenses ajoutées avec succès",
                    "commande_achat_id": commande_achat_id
                }, status=201)

    except Exception as e:
        return Response({"status": False, "error": str(e)}, status=400)
