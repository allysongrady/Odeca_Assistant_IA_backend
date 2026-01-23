from django.core.exceptions import FieldError
from rest_framework.exceptions import ValidationError
from rest_framework.pagination import PageNumberPagination


class CustomPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    
class DynamicExpandMixin:

    def get_queryset(self):
        queryset = super().get_queryset()
        expand_param = self.request.query_params.get('expand', '')

        if not expand_param:
            return queryset

        expands = [e.strip() for e in expand_param.split(',') if e.strip()]
        
        # Validate expands against permit_list_expands if it exists
        if hasattr(self, 'permit_list_expands'):
            invalid_expands = [e for e in expands if e not in self.permit_list_expands]
            if invalid_expands:
                valid_expands = ', '.join(self.permit_list_expands)
                raise ValidationError({
                    'expand': f'Paramètres expand invalides : {invalid_expands}. '
                             f'Paramètres autorisés : {valid_expands}'
                })
        
        orm_paths = [e.replace('.', '__') for e in expands]

        if orm_paths:
            try:
                queryset = queryset.select_related(*orm_paths)
            except FieldError as exc:
                raise ValidationError({'expand': f'Paramètre expand invalide : {str(exc)}. Paths fournis : {orm_paths}'})
        return queryset
    
    def get_serializer_class(self):
        if hasattr(self, 'serializer_class_read') and hasattr(self, 'serializer_class_write'):
            if self.request.method in ['GET', 'HEAD']:
                return self.serializer_class_read
            return self.serializer_class_write
        return super().get_serializer_class()
