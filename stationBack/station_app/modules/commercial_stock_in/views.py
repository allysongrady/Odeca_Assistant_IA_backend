from gestionUtilisateur.utils import DynamicExpandMixin
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filter import commercial_stock_inFilter
from .models import commercial_stock_in
from .serialisers import *
from station_app.modules.commercial_stock_in_histo.models import commercial_stock_in_histo
from station_app.modules.commercial_stock_in_histo.serialisers import I_commercial_stock_in_histoSerializers
from django.db import transaction

from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Sum, F, FloatField
from station_app.modules.commercial_boutique.models import commercial_boutique
from django.db.models.functions import TruncDate
from station_app.modules.commercial_vente.models import commercial_vente

class commercial_stock_inAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = commercial_stock_in.objects.all().order_by('-id')
    serializer_class_read = J_commercial_stock_inSerializers
    serializer_class_write = I_commercial_stock_inSerializers
    filterset_class = commercial_stock_inFilter
    search_fields = []

    permit_list_expands = [
        'boutique_id',
        'boutique_id.type_boutique_id',
        'produit_id',
        'produit_id.code_barres',
    ]

 
    def perform_create(self, serializer):
        with transaction.atomic():

            produit = serializer.validated_data["produit_id"]
            boutique = serializer.validated_data["boutique_id"]
            code_societe = serializer.validated_data["code_societe"]
            prix_vente_new = serializer.validated_data.get("prix_vente")
            qte_add = serializer.validated_data.get("quantite", 0)

            user = self.request.data.get("user_id")
            commande = self.request.data.get("commande_achat_id")
            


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


class point_de_vente_statsAPIView(APIView):
    def get(self, request):
        code_societe = request.query_params.get("code_societe")

        stock_qs = commercial_stock_in.objects.all()

        if code_societe:
            stock_qs = stock_qs.filter(code_societe=code_societe)

        # =========================
        # 1️⃣ POINTS DE VENTE ACTIFS
        # =========================
        boutiques_actives = (
            stock_qs
            .values("boutique_id")
            .annotate(total_qte=Sum("quantite"))
            .filter(total_qte__gt=0)
            .count()
        )

        # =========================
        # 2️⃣ POINTS DE VENTE NON ACTIFS
        # =========================
        total_boutiques = commercial_boutique.objects.count()
        boutiques_non_actives = total_boutiques - boutiques_actives

        # =========================
        # 3️⃣ VALEUR GLOBALE DU STOCK
        # =========================
        valeur_stock = stock_qs.aggregate(
            total=Sum(
                F("quantite") * F("prix_vente"),
                output_field=FloatField()
            )
        )["total"] or 0

        return Response({
            "points_vente_actifs": boutiques_actives,
            "points_vente_non_actifs": boutiques_non_actives,
            "valeur_stock_global": round(valeur_stock, 2)
        })
        
        
class chiffre_affaire_statsAPIView2(APIView):
    def get(self, request):
        date_debut = request.query_params.get("date_debut")
        date_fin = request.query_params.get("date_fin")
        code_societe = request.query_params.get("code_societe")

        if not date_debut or not date_fin:
            return Response({"error": "date_debut et date_fin sont obligatoires"},status=400)

        # ============================
        # FILTRAGE DES VENTES
        # ============================
        vente_qs = commercial_vente.objects.filter(
            date_vente__date__range=[date_debut, date_fin]
        )

        if code_societe:
            vente_qs = vente_qs.filter(code_societe=code_societe)

        # ============================
        # 1️⃣ CHIFFRE D’AFFAIRE JOURNALIER
        # ============================
        ca_journalier = (
            vente_qs
            .annotate(jour=TruncDate("date_vente"))
            .values("jour")
            .annotate(
                chiffre_affaire=Sum("montant_produit")
            )
            .order_by("jour")
        )

        # ============================
        # 2️⃣ STOCK PAR BOUTIQUE
        # ============================
        stock_qs = commercial_stock_in.objects.all()

        if code_societe:
            stock_qs = stock_qs.filter(code_societe=code_societe)

        stock_par_boutique = (
            stock_qs
            .values("boutique_id", "boutique_id__nom")
            .annotate(
                valeur_stock=Sum(
                    F("quantite") * F("prix_vente"),
                    output_field=FloatField()
                )
            )
        )

        # ============================
        # 3️⃣ CA JOURNALIER PAR BOUTIQUE
        # ============================
        ca_par_boutique = (
            vente_qs
            .annotate(jour=TruncDate("date_vente"))
            .values("boutique_id", "boutique_id__nom", "jour")
            .annotate(
                chiffre_affaire=Sum("montant_produit")
            )
            .order_by("boutique_id", "jour")
        )

        return Response({
            "periode": {
                "date_debut": date_debut,
                "date_fin": date_fin
            },
            "chiffre_affaire_journalier": list(ca_journalier),
            "boutiques": {
                "valeur_stock": list(stock_par_boutique),
                "chiffre_affaire_journalier": list(ca_par_boutique)
            }
        })

class chiffre_affaire_statsAPIView(APIView):
    
    def get(self, request):
        date_debut = request.query_params.get("date_debut")
        date_fin = request.query_params.get("date_fin")
        code_societe = request.query_params.get("code_societe")

        if not date_debut or not date_fin:
            return Response(
                {"error": "date_debut et date_fin sont obligatoires"},
                status=400
            )

        # ============================
        # CHIFFRE D’AFFAIRE GLOBAL JOURNALIER
        # ============================
        vente_qs = commercial_vente.objects.filter(
            date_vente__date__range=[date_debut, date_fin]
        )

        if code_societe:
            vente_qs = vente_qs.filter(code_societe=code_societe)

        ca_journalier = list(
            vente_qs
            .annotate(jour=TruncDate("date_vente"))
            .values("jour")
            .annotate(chiffre_affaire=Sum("montant_produit"))
            .order_by("jour")
        )

        # ============================
        # VALEUR DU STOCK PAR BOUTIQUE
        # ============================
        stock_qs = commercial_stock_in.objects.all()

        if code_societe:
            stock_qs = stock_qs.filter(code_societe=code_societe)

        stock_par_boutique = (
            stock_qs
            .values("boutique_id")
            .annotate(
                valeur_stock=Sum(
                    F("quantite") * F("prix_vente"),
                    output_field=FloatField()
                )
            )
        )

        stock_map = {
            item["boutique_id"]: item["valeur_stock"] or 0
            for item in stock_par_boutique
        }

        # ============================
        #  CA JOURNALIER PAR BOUTIQUE
        # ============================
        ca_boutique_qs = (
            vente_qs
            .annotate(jour=TruncDate("date_vente"))
            .values(
                "boutique_id",
                "boutique_id__nom",
                "jour"
            )
            .annotate(chiffre_affaire=Sum("montant_produit"))
            .order_by("boutique_id", "jour")
        )

        # ============================
        # FUSION CA + STOCK
        # ============================
        ca_boutiques = []

        for item in ca_boutique_qs:
            item["valeur_stock"] = round(
                stock_map.get(item["boutique_id"], 0), 2
            )
            ca_boutiques.append(item)

        # ============================
        # RÉPONSE FINALE
        # ============================
        return Response({
            "periode": {
                "date_debut": date_debut,
                "date_fin": date_fin
            },
            "chiffre_affaire_journalier": ca_journalier,
            "boutiques": {
                "chiffre_affaire_journalier": ca_boutiques
            }
        })