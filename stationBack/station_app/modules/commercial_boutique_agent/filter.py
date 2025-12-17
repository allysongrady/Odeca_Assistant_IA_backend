import django_filters
from .models import commercial_boutique_agent


class commercial_boutique_agentFilter(django_filters.FilterSet):
    class Meta:
        model = commercial_boutique_agent
        fields = [ 'id_boutique',
                    'id_boutique__type_boutique_id',
                    'code_societe',
                    'id_user',
                    'id_user__profil_id',
                    'id_user__fonction_id',
        ]
