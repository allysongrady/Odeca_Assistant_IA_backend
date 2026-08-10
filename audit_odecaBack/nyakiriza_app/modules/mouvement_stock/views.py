from decimal import Decimal

from django.db import transaction
from django.utils import timezone
from rest_framework import serializers, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_flex_fields.views import FlexFieldsModelViewSet

from cafe_app.utils import CustomPagination
from gestionUtilisateur.utils import DynamicExpandMixin
from nyakiriza_app.models import StatutEquipement, TypeEquipement, TypeMouvement
from nyakiriza_app.modules.equipements.models import equipements
from nyakiriza_app.modules.stock.models import Stock

from .models import MouvementStock
from .serialisers import (
    J_MouvementStockSerializer,
    I_MouvementStockSerializer,
    SortieStockBulkSerializer,
)

from .filters import MouvementStockFilter

class MouvementStockAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MouvementStock.objects.select_related(
        "type_equipement_id", "commande_id",
        "type_mouvement_id", "utilisateur_id"
    ).all().order_by("-date_mouvement")
    serializer_class_read = J_MouvementStockSerializer
    serializer_class_write = I_MouvementStockSerializer
    pagination_class = CustomPagination
    filterset_class = MouvementStockFilter
    
    
   
    @transaction.atomic
    def perform_create(self, serializer):
        type_equipement = serializer.validated_data["type_equipement_id"]
        type_mouvement = serializer.validated_data["type_mouvement_id"]
        quantite = Decimal(serializer.validated_data["quantite_ajoute"])

        stock, created = Stock.objects.get_or_create(
            type_equipement_id=type_equipement,
            defaults={"quantite": 0}
        )

        stock_avant = stock.quantite

        if type_mouvement.code == "ENTREE":
            stock_apres = stock_avant + quantite
            quantite_mouvement = quantite

        elif type_mouvement.code == "SORTIE":
            if stock_avant < quantite:
                raise serializers.ValidationError({
                    "quantite_ajoute": "Stock insuffisant."
                })
            stock_apres = stock_avant - quantite
            quantite_mouvement = -quantite

        else:
            raise serializers.ValidationError({
                "type_mouvement_id": "Type de mouvement inconnu."
            })

        stock.quantite = stock_apres
        stock.save(update_fields=["quantite"])

        return serializer.save(
            stock_avant=stock_avant,
            quantite_ajoute=quantite_mouvement,
            stock_apres=stock_apres,
        )
   

    permit_list_expands = [
        "type_equipement_id", "commande_id", "type_mouvement_id",
        "utilisateur_id", "utilisateur_id.profil_id",
        "utilisateur_id.fonction_id", "commande_id.fournisseur_id",
        "commande_id.statut_commande_id", "commande_id.type_equipement_id",
    ]

    search_fields = [
        'observation', 'utilisateur_id__prenom',
        'utilisateur_id__telephone', 'utilisateur_id__email_pro',
        'utilisateur_id__profil_id__profil_descr'
    ]

    ordering_fields = [
        "mouvement_stock_id", "type_equipement_id", "commande_id",
        "type_mouvement_id", "stock_avant", "quantite_ajoute",
        "stock_apres", "date_mouvement", "utilisateur_id",
    ]

    @action(detail=False, methods=['post'], url_path='sortie-equipement')
    @transaction.atomic
    def sortie_stock_avec_equipement(self, request):
        """
        Sortie de stock avec affectation d'un équipement spécifique.

        Query params:
            - equipement_id (required)
            - statut_id (required)
            - utilisateur_id (required)
            - observation (optional)
        """
        equipement_id = request.query_params.get('equipement_id')
        statut_id = request.query_params.get('statut_id')
        utilisateur_id = request.query_params.get('utilisateur_id')
        observation = request.query_params.get('observation', '')

        if not equipement_id:
            return Response(
                {"error": "Le paramètre 'equipement_id' est requis"},
                status=status.HTTP_400_BAD_REQUEST
            )

        if not statut_id:
            return Response(
                {"error": "Le paramètre 'statut_id' est requis"},
                status=status.HTTP_400_BAD_REQUEST
            )

        if not utilisateur_id:
            return Response(
                {"error": "Le paramètre 'utilisateur_id' est requis"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            equipement_id = int(equipement_id)
            statut_id = int(statut_id)
            utilisateur_id = int(utilisateur_id)
        except (ValueError, TypeError):
            return Response(
                {"error": "Paramètres invalides"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            equipement = equipements.objects.get(id=equipement_id)
        except equipements.DoesNotExist:
            return Response(
                {"error": f"Équipement {equipement_id} introuvable"},
                status=status.HTTP_404_NOT_FOUND
            )

        type_equipement = equipement.type_equipement_id

        try:
            statut = StatutEquipement.objects.get(id=statut_id)
        except StatutEquipement.DoesNotExist:
            return Response(
                {"error": f"Statut {statut_id} inexistant"},
                status=status.HTTP_404_NOT_FOUND
            )

        try:
            type_mouvement = TypeMouvement.objects.get(code="SORTIE")
        except TypeMouvement.DoesNotExist:
            return Response(
                {"error": "Type de mouvement 'SORTIE' introuvable"},
                status=status.HTTP_404_NOT_FOUND
            )

        equipement.statut_id = statut
        equipement.save()

        date_modification = request.query_params.get('date_modification')
        if date_modification:
            equipements.objects.filter(id=equipement.id).update(date_modification=date_modification)

        mouvement_data = {
            'type_equipement_id': type_equipement.id,
            'type_mouvement_id': type_mouvement.id,
            'quantite_ajoute': 1,
            'utilisateur_id': utilisateur_id,
            'observation': (
                f"Affectation équipement ID {equipement_id}"
                f" ({equipement.numero_kit or 'N/A'}). {observation}"
            )
        }

        mouvement_serializer = I_MouvementStockSerializer(data=mouvement_data)
        mouvement_serializer.is_valid(raise_exception=True)
        mouvement = self.perform_create(mouvement_serializer)

        stock = Stock.objects.get(type_equipement_id=type_equipement)

        equipement.refresh_from_db()

        return Response({
            "message": "Sortie d'équipement enregistrée avec succès",
            "equipement": {
                "id": equipement.id,
                "numero_kit": equipement.numero_kit,
                "numero_serie": equipement.numero_serie,
                "device_id": equipement.device_id,
                "type_equipement_id": equipement.type_equipement_id.id,
                "statut_id": statut_id,
                "date_modification": equipement.date_modification,
            },
            "mouvement": J_MouvementStockSerializer(mouvement).data,
            "stock_actuel": stock.quantite
        }, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=['post'], url_path='sortie-stock')
    @transaction.atomic
    def sortie_stock_bulk(self, request):
        serializer = SortieStockBulkSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data

        type_equipement_id = data["type_equipement_id"]
        list_equipement = data["list_equipement"]
        type_mouvement_id = data["type_mouvement_id"]
        quantite_totale = abs(data["quantite_ajoute"])
        utilisateur_id = data["utilisateur_id"]
        observation = data.get("observation", "")
        statut_id = data["statut_id"]
        date_modification = data.get("date_modification")

        try:
            type_equipement = TypeEquipement.objects.get(id=type_equipement_id)
        except TypeEquipement.DoesNotExist:
            return Response(
                {"error": f"Type d'équipement {type_equipement_id} introuvable"},
                status=status.HTTP_404_NOT_FOUND
            )

        try:
            type_mouvement = TypeMouvement.objects.get(id=type_mouvement_id)
        except TypeMouvement.DoesNotExist:
            return Response(
                {"error": f"Type de mouvement {type_mouvement_id} introuvable"},
                status=status.HTTP_404_NOT_FOUND
            )

        try:
            statut = StatutEquipement.objects.get(id=statut_id)
        except StatutEquipement.DoesNotExist:
            return Response(
                {"error": f"Statut {statut_id} inexistant"},
                status=status.HTTP_404_NOT_FOUND
            )

        equipements_list = list(equipements.objects.filter(id__in=list_equipement))

        found_ids = {e.id for e in equipements_list}
        missing_ids = [eid for eid in list_equipement if eid not in found_ids]
        if missing_ids:
            return Response(
                {"error": f"Équipements introuvables : {missing_ids}"},
                status=status.HTTP_404_NOT_FOUND
            )

        wrong_type_list = [e.id for e in equipements_list if e.type_equipement_id_id != type_equipement_id]
        if wrong_type_list:
            return Response(
                {"error": f"Ces équipements n'appartiennent pas au type {type_equipement_id} : {wrong_type_list}"},
                status=status.HTTP_400_BAD_REQUEST
            )

        if len(list_equipement) != quantite_totale:
            return Response(
                {"error": f"La quantité ({quantite_totale}) ne correspond pas au nombre d'équipements ({len(list_equipement)})"},
                status=status.HTTP_400_BAD_REQUEST
            )

        stock, created = Stock.objects.get_or_create(
            type_equipement_id=type_equipement,
            defaults={"quantite": 0}
        )

        stock_avant = stock.quantite

        if type_mouvement.code == "SORTIE":
            if stock_avant < quantite_totale:
                return Response(
                    {"error": f"Stock insuffisant. Disponible : {stock_avant}, demandé : {quantite_totale}"},
                    status=status.HTTP_400_BAD_REQUEST
                )
            stock_apres = stock_avant - quantite_totale
            quantite_mouvement = -quantite_totale
        elif type_mouvement.code == "ENTREE":
            stock_apres = stock_avant + quantite_totale
            quantite_mouvement = quantite_totale
        else:
            return Response(
                {"error": "Type de mouvement inconnu"},
                status=status.HTTP_400_BAD_REQUEST
            )

        equipements.objects.filter(id__in=list_equipement).update(statut_id=statut)
        if date_modification:
            equipements.objects.filter(id__in=list_equipement).update(date_modification=date_modification)

        stock.quantite = stock_apres
        stock.save(update_fields=["quantite"])

        kit_numbers = [e.numero_kit or str(e.id) for e in equipements_list]
        mouvement = MouvementStock.objects.create(
            type_equipement_id=type_equipement,
            type_mouvement_id=type_mouvement,
            stock_avant=stock_avant,
            quantite_ajoute=quantite_mouvement,
            stock_apres=stock_apres,
            utilisateur_id_id=utilisateur_id,
            observation=(
                f"Affectation équipements ID {list_equipement}"
                f" ({', '.join(kit_numbers)}). {observation}"
            ),
        )

        return Response({
            "message": f"Sortie de {len(list_equipement)} équipement(s) enregistrée avec succès",
            "mouvement": J_MouvementStockSerializer(mouvement).data,
            "stock_actuel": stock.quantite,
            "equipements_modifies": list_equipement,
        }, status=status.HTTP_201_CREATED)
