import django_filters
from django.db.models import Q
from .models import sites_spidernet


class sites_spidernetFilter(django_filters.FilterSet):
    

    class Meta:
        model = sites_spidernet
        fields = [
            # 'province_id',
            # 'commune_id',
            # 'commune_id__PROVINCE_ID',
            # 'zone_id',
            # 'zone_id__COMMUNE_ID',
            # 'zone_id__COMMUNE_ID__PROVINCE_ID',
            # 'colline_id',
            # 'colline_id__ZONE_ID',
            # 'colline_id__ZONE_ID__COMMUNE_ID',
            # 'colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID',
            
        ]
            
  
