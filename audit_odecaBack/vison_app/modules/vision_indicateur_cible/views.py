from rest_flex_fields.views import FlexFieldsModelViewSet
from .filter import vision_indicateur_cibleFilter
from .models import vision_indicateur_cible
from .serialisers import *

class vision_indicateur_cibleAPIView(FlexFieldsModelViewSet):
    queryset = vision_indicateur_cible.objects.all().order_by('-id')
    serializer_class_read = J_vision_indicateur_cibleSerializers 
    serializer_class_write = I_vision_indicateur_cibleSerializers  
    filterset_class=vision_indicateur_cibleFilter
    search_fields = ['code', 'source_collecte']
    permit_list_expands = [
        'id_indicateur_effet',
        'id_indicateur_effet.id_objectif',
        'id_indicateur_effet.id_objectif.id_objectif',
        'id_indicateur_effet.id_objectif.id_pilier',
        'id_indicateur_effet.id_objectif.id_pilier.id_pilier',
        'id_indicateur_effet.id_objectif.id_pilier.id_institution',
        'id_indicateur_effet.id_indicateur_effet',
        'frequence_id',
        'responsable_id',
        'id_indicateur_cible',
    ]
    
    def get_serializer_class(self):
        if hasattr(self, 'serializer_class_read') and hasattr(self, 'serializer_class_write'):
            if self.request.method in ['GET', 'HEAD']:
                return self.serializer_class_read
            return self.serializer_class_write
        return super().get_serializer_class()
    
    def get_queryset(self):
        queryset = super().get_queryset()
        expand_param = self.request.query_params.get('expand', '')
        
        if expand_param:
            # Convert expand parameter to select_related paths
            expands = [e.strip() for e in expand_param.split(',') if e.strip()]
            orm_paths = [e.replace('.', '__') for e in expands]
            
            # Only use valid ORM paths that exist in the model
            valid_paths = []
            for path in orm_paths:
                try:
                    # Test if the path is valid by attempting select_related
                    queryset.select_related(path).first()
                    valid_paths.append(path)
                except:
                    # Skip invalid paths
                    continue
            
            if valid_paths:
                queryset = queryset.select_related(*valid_paths)
        
        return queryset
   