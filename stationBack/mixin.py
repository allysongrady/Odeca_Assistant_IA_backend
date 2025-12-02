from django.core.exceptions import FieldError
from rest_framework.exceptions import ValidationError
from asgiref.sync import sync_to_async

class DynamicExpandMixin:
    async def get_queryset(self):
        base_queryset = await sync_to_async(super().get_queryset)()
        expand_param = self.request.query_params.get('expand', '')
        
        if not expand_param:
            return base_queryset

        expands = [e.strip() for e in expand_param.split(',') if e.strip()]
        orm_paths = [e.replace('.', '__') for e in expands]

        if orm_paths:
            try:
                base_queryset = await sync_to_async(base_queryset.select_related)(*orm_paths)
            except FieldError as exc:
                raise ValidationError({'expand': f'Paramètre expand invalide : {str(exc)}. Paths fournis : {orm_paths}'})
        return base_queryset
    

    def get_serializer_class(self):
        if hasattr(self, 'serializer_class_read') and hasattr(self, 'serializer_class_write'):
            if self.request.method in ['GET', 'HEAD']:
                return self.serializer_class_read
            return self.serializer_class_write
        return super().get_serializer_class()

    def paginate_queryset(self, queryset):
        no_pagination = self.request.query_params.get('no_pagination', 'false').lower() == 'true'
        if no_pagination:
            return None
        return super().paginate_queryset(queryset)
