from gestionUtilisateur.utils import DynamicExpandMixin
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filter import commercial_venteFilter
from .models import commercial_vente
from .serialisers import *
from station_app.modules.commercial_vente_detail.models import commercial_vente_detail
from station_app.modules.commercial_vente_dette.models import commercial_vente_dette
from station_app.modules.commercial_stock_in.models import commercial_stock_in
from django.db.models import Max
from django.db import transaction

class commercial_venteAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = commercial_vente.objects.all().order_by('-id')
    serializer_class_read = J_commercial_venteSerializers
    serializer_class_write = I_commercial_venteSerializers
    filterset_class = commercial_venteFilter
    search_fields = [
    'mode_paiement',
    'boutique_id__nom',
    'boutique_id__code_societe',
    'user_id__nom',
    'user_id__prenom',

    ]
    
    permit_list_expands = [
    'boutique_id',
    'boutique_id.type_boutique_id',
    'user_id',
    'user_id.profil_id',
    'user_id.fonction_id',
    ]

    def perform_create(self, serializer):
        with transaction.atomic():
            last_id = commercial_vente.objects.aggregate(max_id=Max('id'))["max_id"]
            next_id = (last_id + 1) if last_id else 1
            vente_code = f"VT-INT-{str(next_id).zfill(5)}"
            
            data = self.request.data
            mode_paiement = data.get("mode_paiement")
            produits = data.get("produits", [])
            dette_data = data.get("dette")

            # 1️⃣ Création de la vente (OBLIGATOIRE DANS LES DEUX CAS)
            # serializer['vente_code']=vente_code
            vente = serializer.save(vente_code=vente_code)
            

            # 2️⃣ Insertion des produits vendus (OBLIGATOIRE DANS LES DEUX CAS)
            for item in produits:
                g_=commercial_stock_in.objects.filter(produit_id=item.get("produit_id"),boutique_id=data["boutique_id"]).first()
                quntity=g_.quantite-item.get("quantity")
                commercial_vente_detail.objects.create(
                    vente_id=vente,
                    produit_id_id=item.get("produit_id"),
                    quantite=item.get("quantity"),
                    quantite_initiale=g_.quantite,
                    quantite_finale=quntity,
                    prix_vente=item.get("prix_unitaire")
                )
            
                g_.quantite=quntity
                g_.save()

            # 3️⃣ CAS DETTE UNIQUEMENT
            if mode_paiement == "Dette":

                if not dette_data:
                    raise ValueError("Les informations de dette sont obligatoires pour une vente à crédit")

                commercial_vente_dette.objects.create(
                    vente_id=vente,
                    nom_complet=dette_data.get("nom_complet"),
                    telephone=dette_data.get("telephone")
                )
