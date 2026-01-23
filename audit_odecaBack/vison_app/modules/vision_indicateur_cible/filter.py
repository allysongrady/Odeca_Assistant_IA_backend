import django_filters
from .models import vision_indicateur_cible
from django_filters import CharFilter, NumberFilter

class vision_indicateur_cibleFilter(django_filters.FilterSet):
    # Filtres directs
    code = CharFilter(lookup_expr='icontains', help_text="Filtrer par code (contient)")
    source_collecte = CharFilter(lookup_expr='icontains', help_text="Filtrer par source de collecte (contient)")
    val_reference = NumberFilter(help_text="Filtrer par valeur de référence exacte")
    val_reference__gte = NumberFilter(field_name='val_reference', lookup_expr='gte', help_text="Valeur de référence >= ")
    val_reference__lte = NumberFilter(field_name='val_reference', lookup_expr='lte', help_text="Valeur de référence <= ")
    annee_val_reference = NumberFilter(help_text="Filtrer par année de valeur de référence")
    annee_val_reference__gte = NumberFilter(field_name='annee_val_reference', lookup_expr='gte', help_text="Année >= ")
    annee_val_reference__lte = NumberFilter(field_name='annee_val_reference', lookup_expr='lte', help_text="Année <= ")
    
    # Filtres hiérarchiques - Indicateur Effet
    id_indicateur_effet = NumberFilter(help_text="Filtrer par ID indicateur effet")
    id_indicateur_effet__code = CharFilter(field_name='id_indicateur_effet__code', lookup_expr='icontains', help_text="Code indicateur effet (contient)")
    id_indicateur_effet__id_indicateur_effet = NumberFilter(field_name='id_indicateur_effet__id_indicateur_effet', help_text="ID global indicateur effet")
    id_indicateur_effet__id_indicateur_effet__description = CharFilter(field_name='id_indicateur_effet__id_indicateur_effet__description', lookup_expr='icontains', help_text="Description indicateur effet (contient)")
    
    # Filtres hiérarchiques - Objectif
    id_indicateur_effet__id_objectif = NumberFilter(field_name='id_indicateur_effet__id_objectif', help_text="Filtrer par ID objectif")
    id_indicateur_effet__id_objectif__code = CharFilter(field_name='id_indicateur_effet__id_objectif__code', lookup_expr='icontains', help_text="Code objectif (contient)")
    id_indicateur_effet__id_objectif__id_objectif = NumberFilter(field_name='id_indicateur_effet__id_objectif__id_objectif', help_text="ID global objectif")
    id_indicateur_effet__id_objectif__id_objectif__description = CharFilter(field_name='id_indicateur_effet__id_objectif__id_objectif__description', lookup_expr='icontains', help_text="Description objectif (contient)")
    
    # Filtres hiérarchiques - Pilier
    id_indicateur_effet__id_objectif__id_pilier = NumberFilter(field_name='id_indicateur_effet__id_objectif__id_pilier', help_text="Filtrer par ID pilier")
    id_indicateur_effet__id_objectif__id_pilier__code = CharFilter(field_name='id_indicateur_effet__id_objectif__id_pilier__code', lookup_expr='icontains', help_text="Code pilier (contient)")
    id_indicateur_effet__id_objectif__id_pilier__id_pilier = NumberFilter(field_name='id_indicateur_effet__id_objectif__id_pilier__id_pilier', help_text="ID global pilier")
    id_indicateur_effet__id_objectif__id_pilier__id_pilier__description = CharFilter(field_name='id_indicateur_effet__id_objectif__id_pilier__id_pilier__description', lookup_expr='icontains', help_text="Description pilier (contient)")
    
    # Filtres hiérarchiques - Institution
    id_indicateur_effet__id_objectif__id_pilier__id_institution = NumberFilter(field_name='id_indicateur_effet__id_objectif__id_pilier__id_institution', help_text="Filtrer par ID institution")
    id_indicateur_effet__id_objectif__id_pilier__id_institution__nom = CharFilter(field_name='id_indicateur_effet__id_objectif__id_pilier__id_institution__nom', lookup_expr='icontains', help_text="Nom institution (contient)")
    id_indicateur_effet__id_objectif__id_pilier__id_institution__code = CharFilter(field_name='id_indicateur_effet__id_objectif__id_pilier__id_institution__code', lookup_expr='icontains', help_text="Code institution (contient)")
    
    # Filtres pour les relations directes
    frequence_id = NumberFilter(help_text="Filtrer par ID fréquence")
    frequence_id__nom = CharFilter(field_name='frequence_id__nom', lookup_expr='icontains', help_text="Nom fréquence (contient)")
    
    responsable_id = NumberFilter(help_text="Filtrer par ID responsable")
    responsable_id__nom = CharFilter(field_name='responsable_id__nom', lookup_expr='icontains', help_text="Nom responsable (contient)")
    
    id_indicateur_cible = NumberFilter(help_text="Filtrer par ID indicateur cible global")
    id_indicateur_cible__description = CharFilter(field_name='id_indicateur_cible__description', lookup_expr='icontains', help_text="Description indicateur cible (contient)")

    class Meta:
        model = vision_indicateur_cible
        fields = [
            # Champs directs
            'id', 'code', 'source_collecte', 'val_reference', 'annee_val_reference',
            'val_reference__gte', 'val_reference__lte', 'annee_val_reference__gte', 'annee_val_reference__lte',
            
            # Relations directes
            'id_indicateur_effet', 'frequence_id', 'responsable_id', 'id_indicateur_cible',
            
            # Hiérarchie indicateur effet
            'id_indicateur_effet__code', 'id_indicateur_effet__id_indicateur_effet', 
            'id_indicateur_effet__id_indicateur_effet__description',
            
            # Hiérarchie objectif
            'id_indicateur_effet__id_objectif', 'id_indicateur_effet__id_objectif__code',
            'id_indicateur_effet__id_objectif__id_objectif', 'id_indicateur_effet__id_objectif__id_objectif__description',
            
            # Hiérarchie pilier
            'id_indicateur_effet__id_objectif__id_pilier', 'id_indicateur_effet__id_objectif__id_pilier__code',
            'id_indicateur_effet__id_objectif__id_pilier__id_pilier', 'id_indicateur_effet__id_objectif__id_pilier__id_pilier__description',
            
            # Hiérarchie institution
            'id_indicateur_effet__id_objectif__id_pilier__id_institution', 
            'id_indicateur_effet__id_objectif__id_pilier__id_institution__nom',
            'id_indicateur_effet__id_objectif__id_pilier__id_institution__code',
            
            # Relations avec noms
            'frequence_id__nom', 'responsable_id__nom', 'id_indicateur_cible__description',
        ]
