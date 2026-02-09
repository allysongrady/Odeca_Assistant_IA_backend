from rest_framework import viewsets
from .models import starlink_proforma_client
from .serializers import StarlinkProformaClientSerializer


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
