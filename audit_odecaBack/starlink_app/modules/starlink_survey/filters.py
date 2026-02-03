import django_filters
from .models import starlink_survey

class starlink_surveyFilter(django_filters.FilterSet):
    date_insertion = django_filters.DateTimeFilter(field_name='date_insertion',lookup_expr='date')
    date_insertion__gte = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='gte')
    date_insertion__lte = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='lte')
    class Meta:
        model = starlink_survey
        fields = [
            "visibilite_id",
              "travail_id",
              "province_id",
              "commune_id",
              "zone_id",
              "colline_id",
              "obtacle_id",
              "obtacle_trouve_id",
              "emplacement_id",
              "securite_id",
              "travaux_id",
              "id_json",
              "acces_dispose_id",
              "fournisseur_id",
              "technologie_utilise_id",
              "raison_migration_starlink_id",
              ]
  
   