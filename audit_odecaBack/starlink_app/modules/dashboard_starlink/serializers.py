from rest_framework import serializers


class DashboardStatsAggregateSerializer(serializers.Serializer):
    """Serializer pour les statistiques agrégées"""
    date_debut = serializers.DateField(required=False, help_text="Date de début (YYYY-MM-DD)")
    date_fin = serializers.DateField(required=False, help_text="Date de fin (YYYY-MM-DD)")


class DashboardStatsDetailSerializer(serializers.Serializer):
    """Serializer pour les données détaillées"""
    date_debut = serializers.DateField(required=False, help_text="Date de début (YYYY-MM-DD)")
    date_fin = serializers.DateField(required=False, help_text="Date de fin (YYYY-MM-DD)")
    categorie = serializers.ChoiceField(
        choices=['kits', 'surveys', 'installations', 'paiements', 'proformas', 'abonnements', 'tickets'],
        required=False,
        help_text="Catégorie spécifique à retourner"
    )
