"""
Author : franssen <franssen@mediabox.bi>
description : Viewset pour les règles météo (meteo_rule)
date : 2026-02-16
"""

from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from cafe_app.utils import CustomPagination
from .models import MeteoRule
from .serialisers import MeteoRuleSerializer, InsertMeteoRuleSerializer

class MeteoRuleAPIView(viewsets.ModelViewSet):
    queryset = MeteoRule.objects.all().order_by('id')
    serializer_class = MeteoRuleSerializer

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = [
        "indicator",
        "active",
    ]

    search_fields = [
        "indicator__code",
        "indicator__label",
        "description",
    ]

    ordering_fields = [
        "id",
        "weight",
        "active",
        "created_at",
        "indicator",
    ]

    ordering = ["id"]

    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update"]:
            return InsertMeteoRuleSerializer
        return MeteoRuleSerializer
    
    @action(detail=False, methods=["get"], url_path="available-indicators")
    def available_indicators(self, request):
        """
        Retourne la liste des indicateurs disponibles pour créer une règle.
        GET /meteo/meteo_rule/available-indicators/
        """
        from meteo_app.modules.indicateur.models import MeteoIndicator
        
        indicators = MeteoIndicator.objects.all().order_by('code')
        
        data = [
            {
                'id': ind.id,
                'code': ind.code,
                'label': ind.label,
                'unit': getattr(ind, 'unit', None)
            }
            for ind in indicators
        ]
        
        return Response({
            'count': len(data),
            'indicators': data
        })

    @action(detail=False, methods=["get"], url_path="by-indicator")
    def by_indicator(self, request):
        """
        Retourne les règles par indicateur.
        GET /api/meteo-rules/by-indicator/?indicator_id=12&active=true
        """
        indicator_id = request.query_params.get("indicator_id")
        if not indicator_id:
            return Response(
                {"detail": "Le paramètre 'indicator_id' est requis."},
                status=status.HTTP_400_BAD_REQUEST
            )

        qs = self.get_queryset().filter(indicator_id=indicator_id)

        active = request.query_params.get("active")
        if active is not None:
            active_bool = str(active).lower() in ["1", "true", "t", "yes", "y"]
            qs = qs.filter(active=active_bool)

        page = self.paginate_queryset(qs)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)

        serializer = self.get_serializer(qs, many=True)
        return Response({
            "indicator_id": int(indicator_id),
            "count": qs.count(),
            "results": serializer.data
        })

    @action(detail=False, methods=["get"], url_path="grouped-by-indicator")
    def grouped_by_indicator(self, request):
        """
        Optionnel (très utile): retourne toutes les rules groupées par indicator.
        GET /api/meteo-rules/grouped-by-indicator/?active=true
        """
        qs = self.get_queryset().select_related("indicator")

        active = request.query_params.get("active")
        if active is not None:
            active_bool = str(active).lower() in ["1", "true", "t", "yes", "y"]
            qs = qs.filter(active=active_bool)

        data = {}
        for rule in qs:
            key = rule.indicator_id or 0
            if key not in data:
                data[key] = {
                    "indicator_id": rule.indicator_id,
                    "indicator": rule.indicator.code if rule.indicator else None,
                    "rules": []
                }
            data[key]["rules"].append(MeteoRuleSerializer(rule).data)

        # retourne une liste (plus pratique côté frontend)
        return Response(list(data.values()))


    @action(detail=False, methods=["get"], url_path=r"best-by-indicator/(?P<indicator_id>\d+)")
    def best_by_indicator(self, request, indicator_id=None):
        """
        Retourne la règle principale pour un indicateur.
        GET /api/meteo-rules/best-by-indicator/12/?active=true
        """
        qs = self.get_queryset().filter(indicator_id=indicator_id)

        # Par défaut: active=true (tu peux changer si tu veux)
        active_param = request.query_params.get("active", "true")
        if active_param is not None:
            active_bool = str(active_param).lower() in ["1", "true", "t", "yes", "y"]
            qs = qs.filter(active=active_bool)

        # Best rule: weight DESC, id DESC
        rule = qs.order_by("-weight", "-id").first()

        if not rule:
            return Response(
                {
                    "indicator_id": int(indicator_id),
                    "detail": "Aucune règle trouvée pour cet indicateur (selon le filtre)."
                },
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = self.get_serializer(rule)  # serializer READ
        return Response({
            "indicator_id": int(indicator_id),
            "best_rule": serializer.data
        })

    @action(detail=False, methods=["get"], url_path=r"best-by-indicator-code/(?P<code>[^/]+)")
    def best_by_indicator_code(self, request, code=None):
        """
        Variante: chercher l'indicateur via son code.
        GET /api/meteo-rules/best-by-indicator-code/RAIN/?active=true
        """
        qs = self.get_queryset().filter(indicator__code=code)

        active_param = request.query_params.get("active", "true")
        if active_param is not None:
            active_bool = str(active_param).lower() in ["1", "true", "t", "yes", "y"]
            qs = qs.filter(active=active_bool)

        rule = qs.order_by("-weight", "-id").first()

        if not rule:
            return Response(
                {"indicator_code": code, "detail": "Aucune règle trouvée pour ce code indicateur."},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = self.get_serializer(rule)
        return Response({
            "indicator_code": code,
            "indicator_id": rule.indicator_id,
            "best_rule": serializer.data
        })

    @action(detail=False, methods=["post"], url_path="evaluate-measure")
    def evaluate_measure(self, request):
        """
        Évalue une mesure contre toutes les règles actives et crée des alertes si nécessaire.
        POST /meteo/meteo_rule/evaluate-measure/
        Body: {"measure_id": 123}
        """
        from .services import MeteoRuleEvaluationService
        from meteo_app.modules.meteo_indicator_measure.models import MeteoIndicatorMeasure
        
        measure_id = request.data.get('measure_id')
        if not measure_id:
            return Response(
                {'status': 'error', 'message': 'measure_id est requis'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            measure = MeteoIndicatorMeasure.objects.get(id=measure_id)
        except MeteoIndicatorMeasure.DoesNotExist:
            return Response(
                {'status': 'error', 'message': f'Mesure {measure_id} non trouvée'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        result = MeteoRuleEvaluationService.evaluate_measure_against_rules(measure)
        
        return Response(result)
    
    @action(detail=False, methods=["get"], url_path="active-rules-summary")
    def active_rules_summary(self, request):
        """
        Retourne un résumé des règles actives groupées par indicateur.
        GET /meteo/meteo_rule/active-rules-summary/
        """
        from .services import MeteoRuleEvaluationService
        
        summary = MeteoRuleEvaluationService.get_active_rules_summary()
        
        return Response({
            'status': 'success',
            'count': len(summary),
            'rules_by_indicator': summary
        })
