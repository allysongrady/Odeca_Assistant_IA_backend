# import json
# from decimal import Decimal

# from django.db import transaction
# from django.utils import timezone
# from rest_framework import serializers, status
# from rest_framework.decorators import action
# from rest_framework.response import Response
# from rest_flex_fields.views import FlexFieldsModelViewSet

# from cafe_app.utils import CustomPagination
# from django.conf import settings
# from gestionUtilisateur.utils import DynamicExpandMixin
# from nyakiriza_app.models import StatutEquipement, TypeEquipement
# from starlink_app.modules.starlink_type_mouvement.models import starlink_type_mouvement
# from nyakiriza_app.modules.equipements.models import equipements
# from nyakiriza_app.modules.stock.models import Stock
# from starlink_app.services.ebms_client import EBMSError, send_stock_movement_to_ebms

# from .models import MouvementStock
# from .serialisers import (
#     J_MouvementStockSerializer,
#     I_MouvementStockSerializer,
#     SortieStockBulkSerializer,
# )

# from .filters import MouvementStockFilter


# def get_ebms_stock_movement_type(type_mouvement):
#     code = (type_mouvement.code or "").strip().upper()
#     if code == "ENTREE":
#         return settings.EBMS_STOCK_ENTRY_MOVEMENT_TYPE
#     if code == "SORTIE":
#         return settings.EBMS_STOCK_EXIT_MOVEMENT_TYPE
#     return code


# def get_stock_movement_direction(type_mouvement):
#     code = (type_mouvement.code or "").strip().upper()
#     if code.startswith("E"):
#         return "ENTREE"
#     if code.startswith("S"):
#         return "SORTIE"
#     return None


# def get_ebms_payload_override(request):
#     ebms_payload = request.data.get("ebms_payload")
#     if isinstance(ebms_payload, str):
#         try:
#             return json.loads(ebms_payload)
#         except json.JSONDecodeError:
#             raise serializers.ValidationError({"ebms_payload": "Format JSON invalide."})
#     return ebms_payload

# class MouvementStockAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
#     queryset = MouvementStock.objects.select_related(
#         "type_equipement_id", "commande_id",
#         "type_mouvement_id", "utilisateur_id"
#     ).all().order_by("-date_mouvement")
#     serializer_class_read = J_MouvementStockSerializer
#     serializer_class_write = I_MouvementStockSerializer
#     pagination_class = CustomPagination
#     filterset_class = MouvementStockFilter

#     def create(self, request, *args, **kwargs):
#         serializer = self.get_serializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         try:
#             mouvement = self.perform_create(serializer)
#         except EBMSError as exc:
#             return Response(
#                 {
#                     "error": "La communication eBMS stock a echoue",
#                     "details": str(exc),
#                 },
#                 status=status.HTTP_502_BAD_GATEWAY,
#             )

#         headers = self.get_success_headers(serializer.data)
#         data = J_MouvementStockSerializer(mouvement).data
#         data["ebms"] = getattr(mouvement, "_ebms_result", None)
#         return Response(data, status=status.HTTP_201_CREATED, headers=headers)
    
    
   
#     @transaction.atomic
#     def perform_create(self, serializer):
#         type_equipement = serializer.validated_data["type_equipement_id"]
#         type_mouvement = serializer.validated_data["type_mouvement_id"]
#         type_mouvement_direction = get_stock_movement_direction(type_mouvement)
#         quantite = Decimal(serializer.validated_data["quantite_ajoute"])

#         stock, created = Stock.objects.get_or_create(
#             type_equipement_id=type_equipement,
#             defaults={"quantite": 0}
#         )

#         stock_avant = stock.quantite

#         if type_mouvement_direction == "ENTREE":
#             stock_apres = stock_avant + quantite
#             quantite_mouvement = quantite

#         elif type_mouvement_direction == "SORTIE":
#             if stock_avant < quantite:
#                 raise serializers.ValidationError({
#                     "quantite_ajoute": "Stock insuffisant."
#                 })
#             stock_apres = stock_avant - quantite
#             quantite_mouvement = -quantite

#         else:
#             raise serializers.ValidationError({
#                 "type_mouvement_id": (
#                     "Code de mouvement invalide. Utilisez un type dont le code "
#                     "commence par E (entrée) ou S (sortie)."
#                 )
#             })

#         stock.quantite = stock_apres
#         stock.save(update_fields=["quantite"])

#         mouvement = serializer.save(
#             stock_avant=stock_avant,
#             quantite_ajoute=quantite_mouvement,
#             stock_apres=stock_apres,
#         )

#         ebms_payload = get_ebms_payload_override(self.request) if hasattr(self, "request") else None
#         ebms_result = send_stock_movement_to_ebms(
#             type_equipement=type_equipement,
#             quantity=quantite,
#             movement_type=get_ebms_stock_movement_type(type_mouvement),
#             description=mouvement.observation or "",
#             invoice_ref=str(mouvement.commande_id_id or ""),
#             payload_override=ebms_payload,
#         )
#         mouvement._ebms_result = ebms_result
#         return mouvement
   

#     permit_list_expands = [
#         "type_equipement_id", "commande_id", "type_mouvement_id",
#         "utilisateur_id", "utilisateur_id.profil_id",
#         "utilisateur_id.fonction_id", "commande_id.fournisseur_id",
#         "commande_id.statut_commande_id", "commande_id.type_equipement_id",
#     ]

#     search_fields = [
#         'observation', 'utilisateur_id__prenom',
#         'utilisateur_id__telephone', 'utilisateur_id__email_pro',
#         'utilisateur_id__profil_id__profil_descr'
#     ]

#     ordering_fields = [
#         "mouvement_stock_id", "type_equipement_id", "commande_id",
#         "type_mouvement_id", "stock_avant", "quantite_ajoute",
#         "stock_apres", "date_mouvement", "utilisateur_id",
#     ]

#     @action(detail=False, methods=['post'], url_path='sortie-equipement')
#     @transaction.atomic
#     def sortie_stock_avec_equipement(self, request):
#         """
#         Sortie de stock avec affectation d'un équipement spécifique.

#         Query params:
#             - equipement_id (required)
#             - statut_id (required)
#             - utilisateur_id (required)
#             - observation (optional)
#         """
#         equipement_id = request.query_params.get('equipement_id')
#         statut_id = request.query_params.get('statut_id')
#         utilisateur_id = request.query_params.get('utilisateur_id')
#         observation = request.query_params.get('observation', '')

#         if not equipement_id:
#             return Response(
#                 {"error": "Le paramètre 'equipement_id' est requis"},
#                 status=status.HTTP_400_BAD_REQUEST
#             )

#         if not statut_id:
#             return Response(
#                 {"error": "Le paramètre 'statut_id' est requis"},
#                 status=status.HTTP_400_BAD_REQUEST
#             )

#         if not utilisateur_id:
#             return Response(
#                 {"error": "Le paramètre 'utilisateur_id' est requis"},
#                 status=status.HTTP_400_BAD_REQUEST
#             )

#         try:
#             equipement_id = int(equipement_id)
#             statut_id = int(statut_id)
#             utilisateur_id = int(utilisateur_id)
#         except (ValueError, TypeError):
#             return Response(
#                 {"error": "Paramètres invalides"},
#                 status=status.HTTP_400_BAD_REQUEST
#             )

#         try:
#             equipement = equipements.objects.get(id=equipement_id)
#         except equipements.DoesNotExist:
#             return Response(
#                 {"error": f"Équipement {equipement_id} introuvable"},
#                 status=status.HTTP_404_NOT_FOUND
#             )

#         type_equipement = equipement.type_equipement_id

#         try:
#             statut = StatutEquipement.objects.get(id=statut_id)
#         except StatutEquipement.DoesNotExist:
#             return Response(
#                 {"error": f"Statut {statut_id} inexistant"},
#                 status=status.HTTP_404_NOT_FOUND
#             )

#         try:
#             type_mouvement = starlink_type_mouvement.objects.filter(
#                 code__in=["SN", "SORTIE"]
#             ).order_by("code").first()
#             if type_mouvement is None:
#                 raise starlink_type_mouvement.DoesNotExist
#         except starlink_type_mouvement.DoesNotExist:
#             return Response(
#                 {"error": "Type de mouvement de sortie normale ('SN') introuvable"},
#                 status=status.HTTP_404_NOT_FOUND
#             )

#         equipement.statut_id = statut
#         equipement.save()

#         date_modification = request.query_params.get('date_modification')
#         if date_modification:
#             equipements.objects.filter(id=equipement.id).update(date_modification=date_modification)

#         mouvement_data = {
#             'type_equipement_id': type_equipement.id,
#             'type_mouvement_id': type_mouvement.id,
#             'quantite_ajoute': 1,
#             'utilisateur_id': utilisateur_id,
#             'observation': (
#                 f"Affectation équipement ID {equipement_id}"
#                 f" ({equipement.numero_kit or 'N/A'}). {observation}"
#             )
#         }

#         mouvement_serializer = I_MouvementStockSerializer(data=mouvement_data)
#         mouvement_serializer.is_valid(raise_exception=True)
#         try:
#             mouvement = self.perform_create(mouvement_serializer)
#         except EBMSError as exc:
#             transaction.set_rollback(True)
#             return Response(
#                 {
#                     "error": "La communication eBMS stock a echoue",
#                     "details": str(exc),
#                 },
#                 status=status.HTTP_502_BAD_GATEWAY,
#             )

#         stock = Stock.objects.get(type_equipement_id=type_equipement)

#         equipement.refresh_from_db()

#         return Response({
#             "message": "Sortie d'équipement enregistrée avec succès",
#             "equipement": {
#                 "id": equipement.id,
#                 "numero_kit": equipement.numero_kit,
#                 "numero_serie": equipement.numero_serie,
#                 "device_id": equipement.device_id,
#                 "type_equipement_id": equipement.type_equipement_id.id,
#                 "statut_id": statut_id,
#                 "date_modification": equipement.date_modification,
#             },
#             "mouvement": J_MouvementStockSerializer(mouvement).data,
#             "stock_actuel": stock.quantite,
#             "ebms": getattr(mouvement, "_ebms_result", None),
#         }, status=status.HTTP_201_CREATED)

#     @action(detail=False, methods=['post'], url_path='sortie-stock')
#     @transaction.atomic
#     def sortie_stock_bulk(self, request):
#         serializer = SortieStockBulkSerializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         data = serializer.validated_data

#         type_equipement_id = data["type_equipement_id"]
#         list_equipement = data["list_equipement"]
#         type_mouvement_id = data["type_mouvement_id"]
#         quantite_totale = abs(data["quantite_ajoute"])
#         utilisateur_id = data["utilisateur_id"]
#         observation = data.get("observation", "")
#         statut_id = data["statut_id"]
#         date_modification = data.get("date_modification")

#         try:
#             type_equipement = TypeEquipement.objects.get(id=type_equipement_id)
#         except TypeEquipement.DoesNotExist:
#             return Response(
#                 {"error": f"Type d'équipement {type_equipement_id} introuvable"},
#                 status=status.HTTP_404_NOT_FOUND
#             )

#         try:
#             type_mouvement = starlink_type_mouvement.objects.get(id=type_mouvement_id)
#         except starlink_type_mouvement.DoesNotExist:
#             return Response(
#                 {"error": f"Type de mouvement {type_mouvement_id} introuvable"},
#                 status=status.HTTP_404_NOT_FOUND
#             )

#         try:
#             statut = StatutEquipement.objects.get(id=statut_id)
#         except StatutEquipement.DoesNotExist:
#             return Response(
#                 {"error": f"Statut {statut_id} inexistant"},
#                 status=status.HTTP_404_NOT_FOUND
#             )

#         equipements_list = list(equipements.objects.filter(id__in=list_equipement))

#         found_ids = {e.id for e in equipements_list}
#         missing_ids = [eid for eid in list_equipement if eid not in found_ids]
#         if missing_ids:
#             return Response(
#                 {"error": f"Équipements introuvables : {missing_ids}"},
#                 status=status.HTTP_404_NOT_FOUND
#             )

#         wrong_type_list = [e.id for e in equipements_list if e.type_equipement_id_id != type_equipement_id]
#         if wrong_type_list:
#             return Response(
#                 {"error": f"Ces équipements n'appartiennent pas au type {type_equipement_id} : {wrong_type_list}"},
#                 status=status.HTTP_400_BAD_REQUEST
#             )

#         if len(list_equipement) != quantite_totale:
#             return Response(
#                 {"error": f"La quantité ({quantite_totale}) ne correspond pas au nombre d'équipements ({len(list_equipement)})"},
#                 status=status.HTTP_400_BAD_REQUEST
#             )

#         stock, created = Stock.objects.get_or_create(
#             type_equipement_id=type_equipement,
#             defaults={"quantite": 0}
#         )

#         stock_avant = stock.quantite

#         type_mouvement_direction = get_stock_movement_direction(type_mouvement)

#         if type_mouvement_direction == "SORTIE":
#             if stock_avant < quantite_totale:
#                 return Response(
#                     {"error": f"Stock insuffisant. Disponible : {stock_avant}, demandé : {quantite_totale}"},
#                     status=status.HTTP_400_BAD_REQUEST
#                 )
#             stock_apres = stock_avant - quantite_totale
#             quantite_mouvement = -quantite_totale
#         elif type_mouvement_direction == "ENTREE":
#             stock_apres = stock_avant + quantite_totale
#             quantite_mouvement = quantite_totale
#         else:
#             return Response(
#                 {"error": "Code de mouvement invalide. Il doit commencer par E ou S."},
#                 status=status.HTTP_400_BAD_REQUEST
#             )

#         equipements.objects.filter(id__in=list_equipement).update(statut_id=statut)
#         if date_modification:
#             equipements.objects.filter(id__in=list_equipement).update(date_modification=date_modification)

#         stock.quantite = stock_apres
#         stock.save(update_fields=["quantite"])

#         kit_numbers = [e.numero_kit or str(e.id) for e in equipements_list]
#         movement_observation = (
#             f"Affectation equipements ID {list_equipement}"
#             f" ({', '.join(kit_numbers)}). {observation}"
#         )
#         try:
#             ebms_result = send_stock_movement_to_ebms(
#                 type_equipement=type_equipement,
#                 quantity=quantite_totale,
#                 movement_type=get_ebms_stock_movement_type(type_mouvement),
#                 description=movement_observation,
#                 invoice_ref="",
#                 payload_override=get_ebms_payload_override(request),
#             )
#         except EBMSError as exc:
#             transaction.set_rollback(True)
#             return Response(
#                 {
#                     "error": "La communication eBMS stock a echoue",
#                     "details": str(exc),
#                 },
#                 status=status.HTTP_502_BAD_GATEWAY,
#             )

#         mouvement = MouvementStock.objects.create(
#             type_equipement_id=type_equipement,
#             type_mouvement_id=type_mouvement,
#             stock_avant=stock_avant,
#             quantite_ajoute=quantite_mouvement,
#             stock_apres=stock_apres,
#             utilisateur_id_id=utilisateur_id,
#             observation=(
#                 f"Affectation équipements ID {list_equipement}"
#                 f" ({', '.join(kit_numbers)}). {observation}"
#             ),
#         )

#         return Response({
#             "message": f"Sortie de {len(list_equipement)} équipement(s) enregistrée avec succès",
#             "mouvement": J_MouvementStockSerializer(mouvement).data,
#             "stock_actuel": stock.quantite,
#             "equipements_modifies": list_equipement,
#             "ebms": ebms_result,
#         }, status=status.HTTP_201_CREATED)

import json
from decimal import Decimal

from django.db import transaction
from django.utils import timezone
from rest_framework import serializers, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_flex_fields.views import FlexFieldsModelViewSet

from cafe_app.utils import CustomPagination
from django.conf import settings
from gestionUtilisateur.utils import DynamicExpandMixin
from nyakiriza_app.models import StatutEquipement, TypeEquipement
from starlink_app.modules.starlink_type_mouvement.models import starlink_type_mouvement
from nyakiriza_app.modules.equipements.models import equipements
from nyakiriza_app.modules.stock.models import Stock
from starlink_app.services.ebms_client import EBMSError, send_stock_movement_to_ebms

from .models import MouvementStock
from .serialisers import (
    J_MouvementStockSerializer,
    I_MouvementStockSerializer,
    SortieStockBulkSerializer,
)

from .filters import MouvementStockFilter


# --- Direction d'un mouvement de stock (ENTREE / SORTIE) ---
#
# Le referentiel starlink_type_mouvement melange :
#   - des lignes generiques (id 1 = "Entree", id 2 = "Sortie") dont le champ
#     `code` est NULL,
#   - des lignes specifiques avec des codes courts ("EN", "ER", "EI", "EAJ",
#     "ET", "EAU" pour les entrees ; "SN", "SP", "SV", "SD", "SC", "SAJ",
#     "ST", "SAU" pour les sorties).
#
# Aucune ligne n'a jamais eu le code litteral "ENTREE" ou "SORTIE" : comparer
# `type_mouvement.code == "ENTREE"` ne matche donc jamais et provoque
# l'erreur "Type de mouvement inconnu." meme pour des mouvements valides.
# On deduit plutot la direction a partir du prefixe du code (E.../S...),
# avec un repli sur la description quand le code est vide.
def get_movement_direction(type_mouvement):
    code = (type_mouvement.code or "").strip().upper()
    if code.startswith("E"):
        return "ENTREE"
    if code.startswith("S"):
        return "SORTIE"

    description = (type_mouvement.description or "").strip().lower()
    if description.startswith("entr"):
        return "ENTREE"
    if description.startswith("sort"):
        return "SORTIE"

    return None


def get_ebms_stock_movement_type(type_mouvement):
    # Les codes specifiques (EN, SN, ER, SP, ...) sont deja les codes attendus
    # par eBMS : on les transmet tels quels. Seules les entrees generiques
    # (code NULL, id 1/2) sont traduites via les constantes de settings.
    if type_mouvement.code:
        return type_mouvement.code

    direction = get_movement_direction(type_mouvement)
    if direction == "ENTREE":
        return settings.EBMS_STOCK_ENTRY_MOVEMENT_TYPE
    if direction == "SORTIE":
        return settings.EBMS_STOCK_EXIT_MOVEMENT_TYPE
    return type_mouvement.code


def get_ebms_payload_override(request):
    ebms_payload = request.data.get("ebms_payload")
    if isinstance(ebms_payload, str):
        try:
            return json.loads(ebms_payload)
        except json.JSONDecodeError:
            raise serializers.ValidationError({"ebms_payload": "Format JSON invalide."})
    return ebms_payload

class MouvementStockAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MouvementStock.objects.select_related(
        "type_equipement_id", "commande_id",
        "type_mouvement_id", "utilisateur_id"
    ).all().order_by("-date_mouvement")
    serializer_class_read = J_MouvementStockSerializer
    serializer_class_write = I_MouvementStockSerializer
    pagination_class = CustomPagination
    filterset_class = MouvementStockFilter

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            mouvement = self.perform_create(serializer)
        except EBMSError as exc:
            return Response(
                {
                    "error": "La communication eBMS stock a echoue",
                    "details": str(exc),
                },
                status=status.HTTP_502_BAD_GATEWAY,
            )

        headers = self.get_success_headers(serializer.data)
        data = J_MouvementStockSerializer(mouvement).data
        data["ebms"] = getattr(mouvement, "_ebms_result", None)
        return Response(data, status=status.HTTP_201_CREATED, headers=headers)
    
    
   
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
        direction = get_movement_direction(type_mouvement)

        if direction == "ENTREE":
            stock_apres = stock_avant + quantite
            quantite_mouvement = quantite

        elif direction == "SORTIE":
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

        mouvement = serializer.save(
            stock_avant=stock_avant,
            quantite_ajoute=quantite_mouvement,
            stock_apres=stock_apres,
        )

        ebms_payload = get_ebms_payload_override(self.request) if hasattr(self, "request") else None
        ebms_result = send_stock_movement_to_ebms(
            type_equipement=type_equipement,
            quantity=quantite,
            movement_type=get_ebms_stock_movement_type(type_mouvement),
            description=mouvement.observation or "",
            invoice_ref=str(mouvement.commande_id_id or ""),
            payload_override=ebms_payload,
        )
        mouvement._ebms_result = ebms_result
        return mouvement
   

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

        type_mouvement = next(
            (
                tm for tm in starlink_type_mouvement.objects.all()
                if get_movement_direction(tm) == "SORTIE" and not tm.code
            ),
            None,
        )
        if type_mouvement is None:
            # Repli : aucune ligne generique (code NULL) trouvee, on prend
            # la premiere ligne de sortie disponible, quel que soit son code.
            type_mouvement = next(
                (
                    tm for tm in starlink_type_mouvement.objects.all()
                    if get_movement_direction(tm) == "SORTIE"
                ),
                None,
            )
        if type_mouvement is None:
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
        try:
            mouvement = self.perform_create(mouvement_serializer)
        except EBMSError as exc:
            transaction.set_rollback(True)
            return Response(
                {
                    "error": "La communication eBMS stock a echoue",
                    "details": str(exc),
                },
                status=status.HTTP_502_BAD_GATEWAY,
            )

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
            "stock_actuel": stock.quantite,
            "ebms": getattr(mouvement, "_ebms_result", None),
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
            type_mouvement = starlink_type_mouvement.objects.get(id=type_mouvement_id)
        except starlink_type_mouvement.DoesNotExist:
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
        direction = get_movement_direction(type_mouvement)

        if direction == "SORTIE":
            if stock_avant < quantite_totale:
                return Response(
                    {"error": f"Stock insuffisant. Disponible : {stock_avant}, demandé : {quantite_totale}"},
                    status=status.HTTP_400_BAD_REQUEST
                )
            stock_apres = stock_avant - quantite_totale
            quantite_mouvement = -quantite_totale
        elif direction == "ENTREE":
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
        movement_observation = (
            f"Affectation equipements ID {list_equipement}"
            f" ({', '.join(kit_numbers)}). {observation}"
        )
        try:
            ebms_result = send_stock_movement_to_ebms(
                type_equipement=type_equipement,
                quantity=quantite_totale,
                movement_type=get_ebms_stock_movement_type(type_mouvement),
                description=movement_observation,
                invoice_ref="",
                payload_override=get_ebms_payload_override(request),
            )
        except EBMSError as exc:
            transaction.set_rollback(True)
            return Response(
                {
                    "error": "La communication eBMS stock a echoue",
                    "details": str(exc),
                },
                status=status.HTTP_502_BAD_GATEWAY,
            )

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
            "ebms": ebms_result,
        }, status=status.HTTP_201_CREATED)