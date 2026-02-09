from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework import status
from .models import starlink_proforma_client
from .serializers import StarlinkProformaClientSerializer, StarlinkProformaClientCreateSerializer


class StarlinkProformaClientViewSet(viewsets.ModelViewSet):
    queryset = starlink_proforma_client.objects.all().order_by('-date_insertion')
    serializer_class = StarlinkProformaClientSerializer
    filterset_fields = [
        'id_proforma_client',
        'nom_client',
        'is_survey',
        'code_user',
        'proforma_type',
        'reference_proforma',
        'email_client'
    ]
    search_fields = [
        'nom_client',
        'person_contact',
        'telephone_client',
        'email_client',
        'reference_proforma',
        'nif'
    ]
    ordering_fields = [
        'id_proforma_client',
        'nom_client',
        'date_insertion',
        'reference_proforma'
    ]

    def get_serializer_class(self):
        if self.action == 'create':
            return StarlinkProformaClientCreateSerializer
        return StarlinkProformaClientSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        
        # Retourner avec le serializer de lecture pour inclure les relations
        instance = serializer.instance
        output_serializer = StarlinkProformaClientSerializer(instance)
        headers = self.get_success_headers(output_serializer.data)
        return Response(output_serializer.data, status=status.HTTP_201_CREATED, headers=headers)
