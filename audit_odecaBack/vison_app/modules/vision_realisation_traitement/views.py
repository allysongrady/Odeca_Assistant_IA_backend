from gestionUtilisateur.utils import DynamicExpandMixin
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filter import vision_realisation_traitementFilter
from .models import vision_realisation_traitement
from .serialisers import *
from django.db import transaction

class vision_realisation_traitementAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = vision_realisation_traitement.objects.all().order_by('-id')
    serializer_class_read = J_vision_realisation_traitementSerializers 
    serializer_class_write = I_vision_realisation_traitementSerializers  
    filterset_class=vision_realisation_traitementFilter
    search_fields = []
    permit_list_expands = [
    'realisation_id',
    'realisation_id.valeur_cible_id',
    'realisation_id.valeur_cible_id.id_indicateur_cible',
    'realisation_id.valeur_cible_id.id_indicateur_cible.id_indicateur_effet',
    'realisation_id.valeur_cible_id.id_indicateur_cible.id_indicateur_effet.id_objectif',
    'realisation_id.valeur_cible_id.id_indicateur_cible.id_indicateur_effet.id_objectif.id_pilier',
    'realisation_id.valeur_cible_id.id_indicateur_cible.id_indicateur_effet.id_objectif.id_pilier.id_institution',      
    'realisation_id.valeur_cible_id.id_indicateur_cible.frequence_id',
    'realisation_id.valeur_cible_id.id_indicateur_cible.responsable_id',
    'realisation_id.valeur_cible_id.id_variable_cible',
    'realisation_id.user_id',
    'realisation_id.user_id.profil_id',
    'realisation_id.user_id.fonction_id',
    'user_id.profil_id',
    'user_id.fonction_id',
    'statut_id',]
    
    @transaction.atomic
    def perform_create(self, serializer):
        traitement = serializer.save()
        realisation = traitement.realisation_id
        realisation.statut_id = traitement.statut_id
        realisation.save(update_fields=["statut_id"])