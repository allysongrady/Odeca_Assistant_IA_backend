"""
    Author: Generated
    description: Viewset pour les résultats des règles météo
    Date: 2026-02-15
"""
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Count, Q
from cafe_app.utils import CustomPagination
from .rule_models import MeteoRuleResult
from .rule_serializers import MeteoRuleResultSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter


class MeteoRuleResultAPIView(viewsets.ModelViewSet):
    """ViewSet pour les résultats des règles météo"""
    
    queryset = MeteoRuleResult.objects.all().order_by('-created_at')
    serializer_class = MeteoRuleResultSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination
    
    filterset_fields = ['rule_id', 'indicator_measure_id']
    ordering_fields = ['id', 'created_at', 'rule_id', 'indicator_measure_id']
    ordering = ['-created_at']
    
    @action(detail=False, methods=['get'])
    def by_rule(self, request):
        """Résultats groupés par règle"""
        rule_id = request.query_params.get('rule_id')
        
        if not rule_id:
            return Response(
                {'error': 'rule_id est requis'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        results = self.get_queryset().filter(rule_id=rule_id)
        
        stats = {
            'rule_id': rule_id,
            'total_results': results.count(),
            'results': MeteoRuleResultSerializer(results, many=True).data
        }
        
        return Response(stats)
    
    @action(detail=False, methods=['get'])
    def by_measure(self, request):
        """Résultats groupés par mesure"""
        measure_id = request.query_params.get('measure_id')
        
        if not measure_id:
            return Response(
                {'error': 'measure_id est requis'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        results = self.get_queryset().filter(indicator_measure_id=measure_id)
        
        stats = {
            'measure_id': measure_id,
            'total_rules_triggered': results.count(),
            'results': MeteoRuleResultSerializer(results, many=True).data
        }
        
        return Response(stats)
    
    @action(detail=False, methods=['get'])
    def statistics(self, request):
        """Statistiques sur les résultats des règles"""
        queryset = self.get_queryset()
        
        stats = {
            'total_results': queryset.count(),
            'by_rule': list(
                queryset.values('rule_id')
                .annotate(count=Count('id'))
                .order_by('-count')
            ),
            'measures_with_rules': queryset.values('indicator_measure_id').distinct().count()
        }
        
        return Response(stats)
