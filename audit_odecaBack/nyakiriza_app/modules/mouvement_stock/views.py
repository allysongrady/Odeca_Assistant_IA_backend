from rest_framework import status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db import transaction
from django.utils import timezone
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from cafe_app.utils import CustomPagination

from .serialisers import (
    J_MouvementStockSerializer,
    I_MouvementStockSerializer,
)
from .models import MouvementStock
from nyakiriza_app.models import TypeMouvement
from nyakiriza_app.modules.stock.models import Stock
from nyakiriza_app.models import StatutEquipement
from nyakiriza_app.modules.equipements.models import equipements
from nyakiriza_app.modules.stock.models import Stock
from nyakiriza_app.models import TypeEquipement
from django.db import transaction

class MouvementStockAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MouvementStock.objects.select_related(
        "type_equipement_id", "commande_id",
        "type_mouvement_id", "utilisateur_id"
    ).all().order_by("-date_mouvement")
    serializer_class_read = J_MouvementStockSerializer
    serializer_class_write = I_MouvementStockSerializer
    pagination_class = CustomPagination
    
   
    def perform_create(self, serializer):
        with transaction.atomic():
            # Récupérer les données
            type_equipement = serializer.validated_data.get('type_equipement_id')
            quantite_ajoute = float(serializer.validated_data.get('quantite_ajoute', 0))
            
            # Récupérer l'ID du type d'équipement
            type_equipement_id = type_equipement.id if hasattr(type_equipement, 'id') else type_equipement
            
            # Gestion du stock
            stock = Stock.objects.filter(type_equipement_id=type_equipement_id).first()
            
            if stock:
                stock.quantite += quantite_ajoute
                stock.save()
            else:
                Stock.objects.create(
                    type_equipement_id=type_equipement_id,
                    quantite=int(quantite_ajoute)
                )
            
            # Sauvegarder le mouvement de stock
            mouvement = serializer.save()
        
        return mouvement
    filterset_fields = [
        'type_equipement_id', 'commande_id', 'type_mouvement_id',
        'utilisateur_id', 'utilisateur_id__profil_id',
        'utilisateur_id__fonction_id',
    ]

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
        Recherche l'équipement par son ID, met à jour son statut
        et réduit le stock.

        Query params:
            - equipement_id (required): ID de l'équipement
            - statut_id (required): Nouveau statut de l'équipement
            - utilisateur_id (required): ID de l'utilisateur
            - observation (optional): Note sur l'opération
        """
        # Récupérer les paramètres depuis query params
        equipement_id = request.query_params.get('equipement_id')
        statut_id = request.query_params.get('statut_id')
        utilisateur_id = request.query_params.get('utilisateur_id')
        observation = request.query_params.get('observation', '')

        # Validation des paramètres requis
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

        # Conversion en entier
        try:
            equipement_id = int(equipement_id)
            statut_id = int(statut_id)
            utilisateur_id = int(utilisateur_id)
        except (ValueError, TypeError):
            return Response(
                {"error": "Paramètres invalides"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Rechercher l'équipement par ID
        try:
            equipement = equipements.objects.get(id=equipement_id)
        except equipements.DoesNotExist:
            return Response(
                {"error": f"Équipement {equipement_id} introuvable"},
                status=status.HTTP_404_NOT_FOUND
            )

        # Récupérer le type d'équipement
        type_equipement = equipement.type_equipement_id

        # Récupérer le statut d'équipement
        try:
            statut = StatutEquipement.objects.get(id=statut_id)
        except StatutEquipement.DoesNotExist:
            return Response(
                {"error": f"Statut {statut_id} inexistant"},
                status=status.HTTP_404_NOT_FOUND
            )

        # Vérifier que le stock existe
        try:
            stock = Stock.objects.get(type_equipement_id=type_equipement)
        except Stock.DoesNotExist:
            return Response(
                {"error": f"Aucun stock pour type {type_equipement.id}"},
                status=status.HTTP_404_NOT_FOUND
            )

        # Vérifier la disponibilité
        if stock.quantite < 1:
            return Response({
                "error": f"Stock insuffisant. Disponible: {stock.quantite}"
            }, status=status.HTTP_400_BAD_REQUEST)

        # Mettre à jour l'équipement: statut_id et date_modification
        equipement.statut_id = statut
        equipement.date_modification = timezone.now()
        equipement.save()

        # Récupérer le type de mouvement "Sortie"
        try:
            type_mouvement = TypeMouvement.objects.get(id=2)
        except TypeMouvement.DoesNotExist:
            return Response(
                {"error": "Type de mouvement 'SORTIE' introuvable"},
                status=status.HTTP_404_NOT_FOUND
            )

        # Calculer les valeurs de stock
        stock_avant = stock.quantite
        quantite_ajoute = -1  # Sortie d'1 unité
        stock_apres = stock_avant + quantite_ajoute

        # Créer le mouvement
        mouvement_data = {
            'type_equipement_id': type_equipement.id,
            'type_mouvement_id': type_mouvement.id,
            'stock_avant': stock_avant,
            'quantite_ajoute': quantite_ajoute,
            'stock_apres': stock_apres,
            'utilisateur_id': utilisateur_id,
            'observation': (
                f"Affectation équipement ID {equipement_id}"
                f" ({equipement.numero_kit or 'N/A'}). {observation}"
            )
        }

        mouvement_serializer = I_MouvementStockSerializer(data=mouvement_data)
        mouvement_serializer.is_valid(raise_exception=True)
        mouvement = mouvement_serializer.save()

        # Mettre à jour le stock
        stock.quantite = stock_apres
        stock.save()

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
