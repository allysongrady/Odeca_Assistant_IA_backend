
from django.db import models
from django.db.models import Q
from django_filters import rest_framework as filters
from .models import starlink_contrat_kits

class starlink_contrat_kitsFilter(filters.FilterSet):


    class Meta:
        model = starlink_contrat_kits
        fields = [
            'kit_id', 'abonnement_id', 'contrat_id'
        ]

