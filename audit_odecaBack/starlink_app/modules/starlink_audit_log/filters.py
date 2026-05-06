"""
Filtres pour l'API d'audit logging.
Permet de filtrer les logs par utilisateur, action, entité, date, etc.
"""
import django_filters
from .models import AuditLog


class AuditLogFilter(django_filters.FilterSet):
    """
    Filtres avancés pour les logs d'audit.
    """
    # Filtres de base
    action = django_filters.ChoiceFilter(choices=AuditLog.ACTION_CHOICES)
    status = django_filters.ChoiceFilter(choices=AuditLog.STATUS_CHOICES)
    entity_type = django_filters.CharFilter(lookup_expr='icontains')
    entity_id = django_filters.CharFilter(lookup_expr='exact')
    username = django_filters.CharFilter(lookup_expr='icontains')

    # Filtres de date
    created_at = django_filters.DateTimeFilter()
    created_at__gte = django_filters.DateTimeFilter(field_name='created_at', lookup_expr='gte')
    created_at__lte = django_filters.DateTimeFilter(field_name='created_at', lookup_expr='lte')
    created_at__date = django_filters.DateFilter(field_name='created_at', lookup_expr='date')
    created_at__date__gte = django_filters.DateFilter(field_name='created_at', lookup_expr='date__gte')
    created_at__date__lte = django_filters.DateFilter(field_name='created_at', lookup_expr='date__lte')

    # Filtres sur l'utilisateur
    user_id = django_filters.NumberFilter()

    # Filtres sur l'IP
    ip_address = django_filters.CharFilter(lookup_expr='icontains')

    # Filtre sur le message
    message = django_filters.CharFilter(lookup_expr='icontains')

    # Filtres multiples (OR)
    action__in = django_filters.MultipleChoiceFilter(
        field_name='action',
        choices=AuditLog.ACTION_CHOICES,
        lookup_expr='in'
    )

    status__in = django_filters.MultipleChoiceFilter(
        field_name='status',
        choices=AuditLog.STATUS_CHOICES,
        lookup_expr='in'
    )

    entity_type__in = django_filters.CharFilter(
        field_name='entity_type',
        method='filter_entity_types'
    )

    # Filtre par période (today, yesterday, last_7_days, last_30_days, this_month, last_month)
    period = django_filters.CharFilter(method='filter_by_period')

    class Meta:
        model = AuditLog
        fields = [
            'action',
            'status',
            'entity_type',
            'entity_id',
            'username',
            'user_id',
            'ip_address',
            'message',
            'created_at',
        ]

    def filter_entity_types(self, queryset, name, value):
        """
        Filtre par types d'entités multiples (séparés par virgule).
        Exemple: ?entity_type__in=StarlinkClient,starlink_abonnement_paiement
        """
        if not value:
            return queryset

        entity_types = [et.strip() for et in value.split(',')]
        return queryset.filter(entity_type__in=entity_types)

    def filter_by_period(self, queryset, name, value):
        """
        Filtre par période prédéfinie.
        Valeurs acceptées: today, yesterday, last_7_days, last_30_days, this_month, last_month
        """
        from django.utils import timezone
        from datetime import timedelta

        now = timezone.now()

        if value == 'today':
            start_date = now.replace(hour=0, minute=0, second=0, microsecond=0)
            return queryset.filter(created_at__gte=start_date)

        elif value == 'yesterday':
            yesterday = now - timedelta(days=1)
            start_date = yesterday.replace(hour=0, minute=0, second=0, microsecond=0)
            end_date = yesterday.replace(hour=23, minute=59, second=59, microsecond=999999)
            return queryset.filter(created_at__gte=start_date, created_at__lte=end_date)

        elif value == 'last_7_days':
            start_date = now - timedelta(days=7)
            return queryset.filter(created_at__gte=start_date)

        elif value == 'last_30_days':
            start_date = now - timedelta(days=30)
            return queryset.filter(created_at__gte=start_date)

        elif value == 'this_month':
            start_date = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
            return queryset.filter(created_at__gte=start_date)

        elif value == 'last_month':
            first_day_this_month = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
            last_day_last_month = first_day_this_month - timedelta(days=1)
            first_day_last_month = last_day_last_month.replace(day=1)
            return queryset.filter(
                created_at__gte=first_day_last_month,
                created_at__lte=last_day_last_month.replace(hour=23, minute=59, second=59)
            )

        return queryset
