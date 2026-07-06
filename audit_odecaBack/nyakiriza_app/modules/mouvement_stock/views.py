from .serialisers import (
    J_MouvementStockSerializer,
    I_MouvementStockSerializer,
    EntreeStockSerializer,
    SortieStockSerializer,
)
from .models import MouvementStock

from rest_framework import status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db import transaction
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from cafe_app.utils import CustomPagination
from nyakiriza_app.models import Equipement, TypeMouvement
from nyakiriza_app.modules.stock.models import Stock


class MouvementStockAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MouvementStock.objects.select_related(
        "equipement_id", "commande_id", "type_mouvement_id", "utilisateur_id"
    ).all().order_by("-date_mouvement")
    serializer_class_read = J_MouvementStockSerializer
    serializer_class_write = I_MouvementStockSerializer
    pagination_class = CustomPagination

    filterset_fields = [
        'equipement_id',
        'commande_id',
        'type_mouvement_id',
        'utilisateur_id',
        'utilisateur_id__profil_id',
        'utilisateur_id__fonction_id',
    ]

    permit_list_expands = [
        "equipement_id",
        "commande_id",
        "type_mouvement_id",
        "utilisateur_id",
        "utilisateur_id.profil_id",
        "utilisateur_id.fonction_id",
        "commande_id.fournisseur_id",
        "commande_id.statut_commande_id",
        "commande_id.type_equipement_id",
    ]

    search_fields = [
        'observation',
        'utilisateur_id__prenom',
        'utilisateur_id__telephone',
        'utilisateur_id__email_pro',
        'utilisateur_id__profil_id__profil_descr'
    ]

    ordering_fields = [
        "mouvement_stock_id",
        "equipement_id",
        "commande_id",
        "type_mouvement_id",
        "stock_avant",
        "quantite_ajoute",
        "stock_apres",
        "date_mouvement",
        "utilisateur_id",
    ]

    @action(detail=False, methods=['post'], url_path='entree')
    @transaction.atomic
    def entree_stock(self, request):
        """
        Action personnalisée pour gérer l'entrée en stock d'équipements.

        POST /api/nyakiriza/mouvement_stock/entree/
        Body: {
            "equipement_id": 1,
            "quantite": 10,
            "commande_id": 5,  # optionnel
            "observation": "Réception commande X"
        }
        """
        serializer = EntreeStockSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        equipement_id = serializer.validated_data['equipement_id']
        quantite = serializer.validated_data['quantite']
        commande_id = serializer.validated_data.get('commande_id')
        observation = serializer.validated_data.get('observation', '')

        try:
            equipement = Equipement.objects.get(id=equipement_id)
        except Equipement.DoesNotExist:
            return Response(
                {"error": f"Équipement avec l'ID {equipement_id} n'existe pas"},
                status=status.HTTP_404_NOT_FOUND
            )

        # Récupérer le type de mouvement "Entrée"
        type_mouvement, created = TypeMouvement.objects.get_or_create(
            code='ENTREE',
            defaults={'libelle': 'Entrée en stock', 'description': 'Entrée d\'équipements en stock'}
        )

        # Récupérer ou créer le stock pour cet équipement
        stock, created = Stock.objects.get_or_create(
            equipement_id=equipement,
            defaults={'quantite': 0}
        )

        # Enregistrer le mouvement
        stock_avant = stock.quantite
        stock_apres = stock_avant + quantite

        mouvement = MouvementStock.objects.create(
            equipement_id=equipement,
            commande_id_id=commande_id if commande_id else None,
            type_mouvement_id=type_mouvement,
            stock_avant=stock_avant,
            quantite_ajoute=quantite,
            stock_apres=stock_apres,
            utilisateur_id=request.user if request.user.is_authenticated else None,
            observation=observation
        )

        # Mettre à jour le stock
        stock.quantite = stock_apres
        stock.save()

        return Response(
            {
                "message": f"Entrée de {quantite} unité(s) enregistrée avec succès",
                "mouvement": J_MouvementStockSerializer(mouvement).data,
                "stock_actuel": stock.quantite
            },
            status=status.HTTP_201_CREATED
        )

    @action(detail=False, methods=['post'], url_path='sortie')
    @transaction.atomic
    def sortie_stock(self, request):
        """
        Action personnalisée pour gérer la sortie de stock d'équipements.

        POST /api/nyakiriza/mouvement_stock/sortie/
        Body: {
            "equipement_id": 1,
            "quantite": 5,
            "observation": "Affectation projet Y"
        }
        """
        serializer = SortieStockSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        equipement_id = serializer.validated_data['equipement_id']
        quantite = serializer.validated_data['quantite']
        observation = serializer.validated_data.get('observation', '')

        try:
            equipement = Equipement.objects.get(id=equipement_id)
        except Equipement.DoesNotExist:
            return Response(
                {"error": f"Équipement avec l'ID {equipement_id} n'existe pas"},
                status=status.HTTP_404_NOT_FOUND
            )

        # Vérifier que le stock existe
        try:
            stock = Stock.objects.get(equipement_id=equipement)
        except Stock.DoesNotExist:
            return Response(
                {"error": f"Aucun stock trouvé pour l'équipement {equipement_id}"},
                status=status.HTTP_404_NOT_FOUND
            )

        # Vérifier la disponibilité
        if stock.quantite < quantite:
            return Response(
                {
                    "error": f"Stock insuffisant. Disponible: {stock.quantite}, Demandé: {quantite}"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        # Récupérer le type de mouvement "Sortie"
        type_mouvement, created = TypeMouvement.objects.get_or_create(
            code='SORTIE',
            defaults={'libelle': 'Sortie de stock', 'description': 'Sortie d\'équipements du stock'}
        )

        # Enregistrer le mouvement
        stock_avant = stock.quantite
        stock_apres = stock_avant - quantite

        mouvement = MouvementStock.objects.create(
            equipement_id=equipement,
            type_mouvement_id=type_mouvement,
            stock_avant=stock_avant,
            quantite_ajoute=-quantite,  # Négatif pour sortie
            stock_apres=stock_apres,
            utilisateur_id=request.user if request.user.is_authenticated else None,
            observation=observation
        )

        # Mettre à jour le stock
        stock.quantite = stock_apres
        stock.save()

        return Response(
            {
                "message": f"Sortie de {quantite} unité(s) enregistrée avec succès",
                "mouvement": J_MouvementStockSerializer(mouvement).data,
                "stock_actuel": stock.quantite
            },
            status=status.HTTP_201_CREATED
        )
