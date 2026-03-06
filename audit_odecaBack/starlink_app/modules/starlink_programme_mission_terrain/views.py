from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django.db.models import Q, Count
from .models import StarlinkProgrammeMissionTerrain, StarlinkProgrammeMissionTerrainTechnicien
from .serialisers import J_StarlinkProgrammeMissionTerrainSerializer, I_StarlinkProgrammeMissionTerrainSerializer

class StarlinkProgrammeMissionTerrainFilter(filters.FilterSet):
    # Filtres exacts
    client_id = filters.NumberFilter(help_text="Filtrer par ID du client")
    user_id = filters.NumberFilter(help_text="Filtrer par ID de l'utilisateur")
    type_intervention = filters.ChoiceFilter(
        choices=[('INSTALLATION', 'Installation'), ('SURVEY', 'Survey')],
        help_text="Filtrer par type d'intervention"
    )
    
    # Filtres de recherche sur client
    client_nom = filters.CharFilter(
        field_name='client_id__nom',
        lookup_expr='icontains',
        help_text="Recherche par nom du client"
    )
    client_prenom = filters.CharFilter(
        field_name='client_id__prenom',
        lookup_expr='icontains',
        help_text="Recherche par prénom du client"
    )
    client_email = filters.CharFilter(
        field_name='client_id__email',
        lookup_expr='icontains',
        help_text="Recherche par email du client"
    )
    
    # Filtres de recherche sur utilisateur
    user_nom = filters.CharFilter(
        field_name='user_id__nom',
        lookup_expr='icontains',
        help_text="Recherche par nom de l'utilisateur"
    )
    user_prenom = filters.CharFilter(
        field_name='user_id__prenom',
        lookup_expr='icontains',
        help_text="Recherche par prénom de l'utilisateur"
    )
    
    # Filtres de plage
    id_min = filters.NumberFilter(field_name='id', lookup_expr='gte', help_text="ID minimum")
    id_max = filters.NumberFilter(field_name='id', lookup_expr='lte', help_text="ID maximum")
    
    date_declaration_min = filters.DateTimeFilter(
        field_name='date_declaration',
        lookup_expr='gte',
        help_text="Date de déclaration minimum"
    )
    date_declaration_max = filters.DateTimeFilter(
        field_name='date_declaration',
        lookup_expr='lte',
        help_text="Date de déclaration maximum"
    )
    
    date_intervention_min = filters.DateTimeFilter(
        field_name='date_intervention',
        lookup_expr='gte',
        help_text="Date d'intervention minimum"
    )
    date_intervention_max = filters.DateTimeFilter(
        field_name='date_intervention',
        lookup_expr='lte',
        help_text="Date d'intervention maximum"
    )
    
    # Filtre de recherche globale
    search = filters.CharFilter(method='filter_search', help_text="Recherche globale")
    
    def filter_search(self, queryset, name, value):
        if value:
            return queryset.filter(
                Q(client_id__nom__icontains=value) |
                Q(client_id__prenom__icontains=value) |
                Q(client_id__email__icontains=value) |
                Q(user_id__nom__icontains=value) |
                Q(user_id__prenom__icontains=value) |
                Q(type_intervention__icontains=value)
            )
        return queryset
    
    class Meta:
        model = StarlinkProgrammeMissionTerrain
        fields = [
            'client_id', 'user_id', 'type_intervention',
            'client_nom', 'client_prenom', 'client_email',
            'user_nom', 'user_prenom',
            'id_min', 'id_max',
            'date_declaration_min', 'date_declaration_max',
            'date_intervention_min', 'date_intervention_max',
            'search'
        ]


class StarlinkProgrammeMissionTerrainAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkProgrammeMissionTerrain.objects.all()
    serializer_class_read = J_StarlinkProgrammeMissionTerrainSerializer
    serializer_class_write = I_StarlinkProgrammeMissionTerrainSerializer
    filterset_class = StarlinkProgrammeMissionTerrainFilter
    search_fields = [
        'client_id__nom',
        'client_id__prenom',
        'client_id__email',
        'user_id__nom',
        'user_id__prenom',
        'type_intervention'
    ]
    ordering_fields = [
        'id', 'date_declaration', 'date_intervention',
        'type_intervention', 'client_id', 'user_id'
    ]
    ordering = ['-date_declaration']
    permit_list_expands = [
        'client_id',
        'user_id',
    ]
    
    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return self.serializer_class_read
        return self.serializer_class_write
    
    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.select_related('client_id', 'user_id')
    
    @action(detail=True, methods=['post'], url_path='assigner-techniciens')
    def assigner_techniciens(self, request, pk=None):
        """Action personnalisée pour assigner des techniciens à un programme existant"""
        programme = self.get_object()
        technicien_ids = request.data.get('technicien_ids', [])
        
        if not technicien_ids:
            return Response(
                {'error': 'La liste technicien_ids est requise'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        from django.db import connection
        from gestionUtilisateur.modules.admin_user.models import admin_user_new
        
        assignations_creees = []
        erreurs = []
        
        with connection.cursor() as cursor:
            for technicien_id in technicien_ids:
                try:
                    if admin_user_new.objects.filter(admin_id=technicien_id).exists():
                        cursor.execute(
                            """
                            INSERT INTO starlink.starlink_programme_mission_terrain_technicien 
                            (programme_id, survey_technicien_id, date_assignation)
                            VALUES (%s, %s, CURRENT_TIMESTAMP)
                            ON CONFLICT (programme_id, survey_technicien_id) DO NOTHING
                            """,
                            [programme.id, technicien_id]
                        )
                        if cursor.rowcount > 0:
                            assignations_creees.append(technicien_id)
                    else:
                        erreurs.append(f"Technicien {technicien_id} n'existe pas")
                except Exception as e:
                    erreurs.append(f"Erreur pour technicien {technicien_id}: {str(e)}")
        
        return Response({
            'message': f'{len(assignations_creees)} technicien(s) assigné(s)',
            'assignations_creees': assignations_creees,
            'erreurs': erreurs
        }, status=status.HTTP_200_OK)
    
    @action(detail=True, methods=['delete'], url_path='retirer-technicien/(?P<technicien_id>[^/.]+)')
    def retirer_technicien(self, request, pk=None, technicien_id=None):
        """Action personnalisée pour retirer un technicien d'un programme"""
        programme = self.get_object()
        
        from django.db import connection
        
        try:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    DELETE FROM starlink.starlink_programme_mission_terrain_technicien 
                    WHERE programme_id = %s AND technicien_id = %s
                    """,
                    [programme.id, technicien_id]
                )
                
                if cursor.rowcount > 0:
                    return Response(
                        {'message': f'Technicien {technicien_id} retiré du programme'},
                        status=status.HTTP_200_OK
                    )
                else:
                    return Response(
                        {'error': f'Technicien {technicien_id} n\'est pas assigné à ce programme'},
                        status=status.HTTP_404_NOT_FOUND
                    )
        except Exception as e:
            return Response(
                {'error': f'Erreur lors de la suppression: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
