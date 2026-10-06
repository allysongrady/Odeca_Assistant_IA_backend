from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import action
from django.db.models import Q
from django_filters import rest_framework as filters
from .models import starlink_proforma_client
from .serializers import StarlinkProformaClientSerializer, StarlinkProformaClientCreateSerializer
from starlink_app.modules.starlink_proforma_kit.models import starlink_proforma_kit
from starlink_app.modules.starlink_proforma_abonnement.models import starlink_proforma_abonnement


class StarlinkProformaClientFilter(filters.FilterSet):
    date_debut = filters.DateFilter(field_name='date_insertion__date', lookup_expr='gte')
    date_fin = filters.DateFilter(field_name='date_insertion__date', lookup_expr='lte')
    
    class Meta:
        model = starlink_proforma_client
        fields = {
            'id_proforma_client': ['exact'],
            'nom_client': ['exact', 'icontains'],
            'is_survey': ['exact'],
            'is_installation': ['exact'],
            'is_support': ['exact'],
            'is_ott': ['exact'],
            'est_notifier': ['exact'],
            'statut_validation': ['exact'],
            'code_user': ['exact'],
            'proforma_type': ['exact'],
            'reference_proforma': ['exact', 'icontains'],
            'email_client': ['exact', 'icontains'],
            'date_insertion': ['exact', 'gte', 'lte'],
        }


class StarlinkProformaClientViewSet(viewsets.ModelViewSet):
    queryset = starlink_proforma_client.objects.all().order_by('-date_insertion')
    serializer_class = StarlinkProformaClientSerializer
    filterset_class = StarlinkProformaClientFilter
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
        'reference_proforma',
        'statut_validation',
    ]

    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Filtre par kit_id
        kit_id = self.request.query_params.get('kit_id', None)
        if kit_id:
            # Récupérer les IDs des proformas qui ont ce kit
            proforma_ids = starlink_proforma_kit.objects.filter(
                kit_id=kit_id
            ).values_list('id_proformat_client', flat=True)
            queryset = queryset.filter(id_proforma_client__in=proforma_ids)
        
        # Filtre par abonnement_id
        abonnement_id = self.request.query_params.get('abonnement_id', None)
        if abonnement_id:
            # Récupérer les IDs des proformas qui ont cet abonnement
            proforma_ids = starlink_proforma_abonnement.objects.filter(
                abonnement_id=abonnement_id
            ).values_list('id_proformat_client', flat=True)
            queryset = queryset.filter(id_proforma_client__in=proforma_ids)
        
        return queryset

    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return StarlinkProformaClientCreateSerializer
        return StarlinkProformaClientSerializer

    def get_serializer_context(self):
        context = super().get_serializer_context()
        context['request'] = self.request
        return context

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        
        # Retourner avec le serializer de lecture pour inclure les relations
        instance = serializer.instance
        output_serializer = StarlinkProformaClientSerializer(instance, context={'request': request})
        headers = self.get_success_headers(output_serializer.data)
        return Response(output_serializer.data, status=status.HTTP_201_CREATED, headers=headers)

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        
        # Retourner avec le serializer de lecture pour inclure les relations
        output_serializer = StarlinkProformaClientSerializer(serializer.instance, context={'request': request})
        return Response(output_serializer.data)

    @action(detail=True, methods=['post'], url_path='validation')
    def validation(self, request, pk=None):
        proforma = self.get_object()
        try:
            statut = int(request.data.get('statut_validation'))
        except (TypeError, ValueError):
            statut = None
        decisions_valides = {
            starlink_proforma_client.STATUT_VALIDATION_VALIDEE,
            starlink_proforma_client.STATUT_VALIDATION_REJETEE,
        }

        if statut not in decisions_valides:
            return Response(
                {
                    'statut_validation': (
                        'Valeurs attendues: 2 (validée) ou 3 (rejetée). '
                        'Le statut 4 (Facturée) est géré automatiquement à la création d\'une facture.'
                    )
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        if proforma.statut_validation == starlink_proforma_client.STATUT_VALIDATION_FACTUREE:
            return Response(
                {'detail': 'Cette proforma est déjà facturée et ne peut plus être modifiée manuellement.'},
                status=status.HTTP_409_CONFLICT,
            )

        if proforma.statut_validation != starlink_proforma_client.STATUT_VALIDATION_EN_ATTENTE:
            return Response(
                {'detail': 'Cette proforma a déjà été traitée.'},
                status=status.HTTP_409_CONFLICT,
            )

        proforma.statut_validation = statut
        proforma.save(update_fields=['statut_validation'])
        return Response(
            StarlinkProformaClientSerializer(
                proforma,
                context={'request': request},
            ).data,
            status=status.HTTP_200_OK,
        )
