from .serialisers import (
    J_CommandeSerializer,
    I_CommandeSerializer,
)
from .models import Commande
from nyakiriza_app.models import TypeEquipement

from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from cafe_app.utils import CustomPagination
from rest_framework import serializers

class CommandeAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = Commande.objects.select_related(
        "statut_commande_id", "fournisseur_id", "type_equipement_id"
    ).all().order_by("-created_at")
    serializer_class_read = J_CommandeSerializer
    serializer_class_write = I_CommandeSerializer
    pagination_class = CustomPagination
    
    def perform_create(self, serializer):
        try:
            # Récupérer l'objet TypeEquipement directement depuis les données validées
            type_equipement = serializer.validated_data.get('type_equipement')
            
            # Ou si c'est un ID, le récupérer correctement
            if type_equipement is None:
                type_equipement_id = serializer.validated_data.get('type_equipement_id')
                if isinstance(type_equipement_id, int):
                    type_equipement = TypeEquipement.objects.get(id=type_equipement_id)
                else:
                    type_equipement = type_equipement_id  # C'est déjà un objet
            
            GetlastCommade = Commande.objects.order_by('-commande_id').first()
            if GetlastCommade:
                commande_id = GetlastCommade.commande_id + 1
            else:
                commande_id = 1
                
            code_type = type_equipement.code if type_equipement else "GEN"
            date_str = serializer.validated_data.get('date_commande').strftime("%Y%m%d")
            reference = f"CMD-{code_type}-{date_str}-{str(commande_id).zfill(3)}"
            commande = serializer.save(reference=reference)
        
        except Exception as e:
            raise serializers.ValidationError(f"Erreur lors de la génération de la référence : {str(e)}")
        
        return commande

    filterset_fields = [
        'fournisseur_id',
        'statut_commande_id',
        'type_equipement_id',
        'date_commande',
        'date_livraison_prevue',
        'fournisseur_id__pays_id',
        'fournisseur_id__devise_id',
    ]

    permit_list_expands = [
        "fournisseur_id",
        "statut_commande_id",
        "type_equipement_id",
        "fournisseur_id.pays_id",
        "fournisseur_id.devise_id",
    ]

    search_fields = [
        'reference',
        'observation',
        'fournisseur_id__raison_sociale',
        'fournisseur_id__nom_commercial',
        'fournisseur_id__telephone',
        'fournisseur_id__email'
    ]

    ordering_fields = [
        "commande_id",
        "reference",
        "fournisseur_id",
        "type_equipement_id",
        "date_commande",
        "date_livraison_prevue",
        "statut_commande_id",
        "created_at",
        "updated_at",
    ]
