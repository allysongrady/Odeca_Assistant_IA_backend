from .models import cafe_site
from .serialisers import jointurecafe_siteSerializers
from cafe_app.modules.cafe_site_achat.models import cafe_site_achat
from cafe_app.modules.cafe_site_achat.serialisers import insertcafe_site_achatSerializers2
from rest_framework import viewsets
from rest_framework.views import APIView
from django_filters.rest_framework import DjangoFilterBackend
from cafe_app.modules.cafe_cafeiculteur.models import cafe_cafeiculteur
from rest_framework.decorators import api_view
from rest_framework.filters import SearchFilter
from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response
from django.db.models import Count, Sum ,Q
from cafe_app.modules.cafe_region.models import cafe_region
from django.db.models.functions import Coalesce
from cafe_app.modules.cafe_site_proprio.models import cafe_site_proprio
from django_filters import rest_framework as filters
from rest_framework import status
from django.db.models import Subquery
from geopy.distance import distance
from collections import defaultdict
import json
from django.http import StreamingHttpResponse
from django.db import connection
from collections import namedtuple
class CustomPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
            
class CafeSiteSummaryView(APIView):
    pagination_class = CustomPagination
    
    def get(self, request):
        region_id = request.query_params.get('REGION_ID')
        proprietaire_site_id = request.query_params.get('PROPRIETAIRE_SITE_ID')
        is_prive = request.query_params.get('IS_PRIVE')
        confirm = request.query_params.get('CONFIRM')
        

        base_query = """
        WITH 
        cafe_count_all AS (
            SELECT 
                cc."REFERENCE_ID" AS site_id,
                COUNT(*) AS nb_caf_all
            FROM cafe_cafeiculteur cc
            WHERE cc."IS_DOUBLON" = 0
            GROUP BY cc."REFERENCE_ID"
        ),

        cafe_count_today AS (
            SELECT 
                cc."REFERENCE_ID" AS site_id,
                COUNT(*) AS nb_caf_today
            FROM cafe_cafeiculteur cc
            WHERE cc."IS_DOUBLON" = 0
                AND cc."DATE_INSERTION"::date = CURRENT_DATE
            GROUP BY cc."REFERENCE_ID"
        ),

        achat_sum_all AS (
            SELECT 
                ca."SITE_ID" AS site_id,
                SUM(ca."QTE_A") AS sum_qte_a_all,
                SUM(ca."QTE_B") AS sum_qte_b_all
            FROM cafe_site_achat ca
            WHERE ca."DOUBLON_APUR" = 0
            GROUP BY ca."SITE_ID"
        ),

        achat_sum_today AS (
            SELECT 
                ca."SITE_ID" AS site_id,
                SUM(ca."QTE_A") AS sum_qte_a_today,
                SUM(ca."QTE_B") AS sum_qte_b_today
            FROM cafe_site_achat ca
            WHERE ca."DOUBLON_APUR" = 0
                AND ca."DATE_INSERTION"::date = CURRENT_DATE
            GROUP BY ca."SITE_ID"
        )

        SELECT 
            cs."SITE_ID",
            cs."SITE",
            cst."TYPE_SITE_DESCR",
            csp."PROPRIETAIRE_SITE_DESCR",
            cs."CONFIRM",
            cr."REGION_DESCR",
            cs."RESPONSABLE",
            cs."TEL_RESPONSABLE",
            COALESCE(ca_all.nb_caf_all, 0) AS "NB_CAF_ALL",
            COALESCE(ca_today.nb_caf_today, 0) AS "NB_CAF_TODAY",
            COALESCE(a_all.sum_qte_a_all, 0) AS "SUM_QTE_A_ALL",
            COALESCE(a_all.sum_qte_b_all, 0) AS "SUM_QTE_B_ALL",
            COALESCE(a_today.sum_qte_a_today, 0) AS "SUM_QTE_A_TODAY",
            COALESCE(a_today.sum_qte_b_today, 0) AS "SUM_QTE_B_TODAY"

        FROM public.cafe_site cs 
        LEFT JOIN cafe_site_type cst ON cst."TYPE_SITE_ID" = cs."TYPE_SITE_ID"
        LEFT JOIN cafe_site_proprio csp ON csp."PROPRIETAIRE_SITE_ID" = cs."PROPRIETAIRE_SITE_ID"
        LEFT JOIN cafe_region cr ON cr."REGION_ID" = cs."RT"

        LEFT JOIN cafe_count_all ca_all ON ca_all.site_id = cs."SITE_ID"
        LEFT JOIN cafe_count_today ca_today ON ca_today.site_id = cs."SITE_ID"
        LEFT JOIN achat_sum_all a_all ON a_all.site_id = cs."SITE_ID"
        LEFT JOIN achat_sum_today a_today ON a_today.site_id = cs."SITE_ID"

        WHERE cs."TYPE_SITE_ID" IN (1,2)
            AND cs."IS_DOUBLON" = 0
        """

        params = []
        
        if region_id:
            base_query += " AND cr.\"REGION_ID\" = %s"
            params.append(region_id)
             
        if is_prive is not None:
            is_prive = str(is_prive).strip()
            if is_prive == "1":
                base_query += ' AND csp."PROPRIETAIRE_SITE_ID" = %s'
                params.append("1")
            else:
                base_query += ' AND csp."PROPRIETAIRE_SITE_ID" != %s'
                params.append("1")
                
        elif proprietaire_site_id:
            base_query += ' AND csp."PROPRIETAIRE_SITE_ID" = %s'
            params.append(proprietaire_site_id)

        if confirm:
            base_query += " AND cs.\"CONFIRM\" = %s"
            params.append(confirm)
        

        base_query += " ORDER BY cs.\"SITE\" ASC;"
        
        try:
            with connection.cursor() as cursor:
                if params:
                    cursor.execute(base_query, params)
                else:
                    cursor.execute(base_query)

                columns = [col[0] for col in cursor.description]
                
                # Convertir les résultats en liste de dictionnaires
                results = [
                    dict(zip(columns, row))
                    for row in cursor.fetchall()
                ]

            # Pagination des résultats
            paginator = self.pagination_class()
            page = paginator.paginate_queryset(results, request)
            
            if page is not None:
                return paginator.get_paginated_response(page)

            return Response(results, status=status.HTTP_200_OK)

        except Exception as e:
            return Response(
                {"error": f"Erreur d'exécution de la requête: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class CafeSiteSummary_confirmView(APIView):
    pagination_class = CustomPagination
    
    def get(self, request):
        region_id = request.query_params.get('REGION_ID')
        proprietaire_site_id = request.query_params.get('PROPRIETAIRE_SITE_ID')
        is_prive = request.query_params.get('IS_PRIVE')

        base_query = """
        WITH 
        cafe_count_all AS (
            SELECT 
                cc."REFERENCE_ID" AS site_id,
                COUNT(*) AS nb_caf_all
            FROM cafe_cafeiculteur cc
            WHERE cc."IS_DOUBLON" = 0
            GROUP BY cc."REFERENCE_ID"
        ),

        cafe_count_today AS (
            SELECT 
                cc."REFERENCE_ID" AS site_id,
                COUNT(*) AS nb_caf_today
            FROM cafe_cafeiculteur cc
            WHERE cc."IS_DOUBLON" = 0
                AND cc."DATE_INSERTION"::date = CURRENT_DATE
            GROUP BY cc."REFERENCE_ID"
        ),

        achat_sum_all AS (
            SELECT 
                ca."SITE_ID" AS site_id,
                SUM(ca."QTE_A") AS sum_qte_a_all,
                SUM(ca."QTE_B") AS sum_qte_b_all
            FROM cafe_site_achat ca
            WHERE ca."DOUBLON_APUR" = 0
            GROUP BY ca."SITE_ID"
        ),

        achat_sum_today AS (
            SELECT 
                ca."SITE_ID" AS site_id,
                SUM(ca."QTE_A") AS sum_qte_a_today,
                SUM(ca."QTE_B") AS sum_qte_b_today
            FROM cafe_site_achat ca
            WHERE ca."DOUBLON_APUR" = 0
                AND ca."DATE_INSERTION"::date = CURRENT_DATE
            GROUP BY ca."SITE_ID"
        )

        SELECT 
            cs."SITE_ID",
            cs."SITE",
            cst."TYPE_SITE_DESCR",
            csp."PROPRIETAIRE_SITE_DESCR",
            cs."CONFIRM",
            cr."REGION_DESCR",
            cs."RESPONSABLE",
            cs."TEL_RESPONSABLE",
            COALESCE(ca_all.nb_caf_all, 0) AS "NB_CAF_ALL",
            COALESCE(ca_today.nb_caf_today, 0) AS "NB_CAF_TODAY",
            COALESCE(a_all.sum_qte_a_all, 0) AS "SUM_QTE_A_ALL",
            COALESCE(a_all.sum_qte_b_all, 0) AS "SUM_QTE_B_ALL",
            COALESCE(a_today.sum_qte_a_today, 0) AS "SUM_QTE_A_TODAY",
            COALESCE(a_today.sum_qte_b_today, 0) AS "SUM_QTE_B_TODAY"

        FROM public.cafe_site cs 
        LEFT JOIN cafe_site_type cst ON cst."TYPE_SITE_ID" = cs."TYPE_SITE_ID"
        LEFT JOIN cafe_site_proprio csp ON csp."PROPRIETAIRE_SITE_ID" = cs."PROPRIETAIRE_SITE_ID"
        LEFT JOIN cafe_region cr ON cr."REGION_ID" = cs."RT"

        LEFT JOIN cafe_count_all ca_all ON ca_all.site_id = cs."SITE_ID"
        LEFT JOIN cafe_count_today ca_today ON ca_today.site_id = cs."SITE_ID"
        LEFT JOIN achat_sum_all a_all ON a_all.site_id = cs."SITE_ID"
        LEFT JOIN achat_sum_today a_today ON a_today.site_id = cs."SITE_ID"

        WHERE cs."TYPE_SITE_ID" IN (1,2)
            AND cs."IS_DOUBLON" = 0
            AND cs."CONFIRM" = 0
            AND (
                COALESCE(a_all.sum_qte_a_all, 0) > 0
                OR COALESCE(a_all.sum_qte_b_all, 0) > 0
                OR COALESCE(ca_all.nb_caf_all, 0) > 0
            )
        """

        params = []
        
        if region_id:
            base_query += " AND cr.\"REGION_ID\" = %s"
            params.append(region_id)
             
        if is_prive is not None:
            is_prive = str(is_prive).strip()
            if is_prive == "1":
                base_query += ' AND csp."PROPRIETAIRE_SITE_ID" = %s'
                params.append("1")
            else:
                base_query += ' AND csp."PROPRIETAIRE_SITE_ID" != %s'
                params.append("1")
                
        elif proprietaire_site_id:
            base_query += ' AND csp."PROPRIETAIRE_SITE_ID" = %s'
            params.append(proprietaire_site_id)
        
        try:
            with connection.cursor() as cursor:
                if params:
                    cursor.execute(base_query, params)
                else:
                    cursor.execute(base_query)

                columns = [col[0] for col in cursor.description]
                
                results = [
                    dict(zip(columns, row))
                    for row in cursor.fetchall()
                ]

            paginator = self.pagination_class()
            page = paginator.paginate_queryset(results, request)
            
            if page is not None:
                return paginator.get_paginated_response(page)

            return Response(results, status=status.HTTP_200_OK)

        except Exception as e:
            return Response(
                {"error": f"Erreur d'exécution de la requête: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
class cafeiculteur_au_dela_de_500m_du_sdl_ctStreamView(APIView):
    def get(self, request):
        try:
            # Récupérer tous les sites TYPE_SITE_ID = 1 ou 2
            sites = list(cafe_site.objects.filter(TYPE_SITE_ID__in=[1, 2]).values(
                'SITE_ID', 'LATITUDE', 'LONGITUDE', 'SITE', 'TYPE_SITE_ID'
            ))

            # Récupérer tous les caféiculteurs liés à ces sites
            cafeiculteurs = cafe_cafeiculteur.objects.filter(
                REFERENCE_ID__in=[s['SITE_ID'] for s in sites]
            ).values(
                'CAFEICULTEUR_ID', 'NOM', 'PRENOM', 'LATITUDE', 'LONGITUDE', 'REFERENCE_ID'
            )

            # Regrouper les caféiculteurs par site pour éviter les requêtes répétées
            cafeiculteurs_map = defaultdict(list)
            for cf in cafeiculteurs:
                cafeiculteurs_map[cf['REFERENCE_ID']].append(cf)

            def stream_data():
                yield '{"results": ['
                first = True

                for site in sites:
                    try:
                        site_coord = (float(site['LATITUDE']), float(site['LONGITUDE']))
                    except (ValueError, TypeError):
                        continue

                    loin_cafeiculteurs = []
                    for cf in cafeiculteurs_map.get(site['SITE_ID'], []):
                        try:
                            cf_coord = (float(cf['LATITUDE']), float(cf['LONGITUDE']))
                        except (ValueError, TypeError):
                            continue

                        dist = distance(site_coord, cf_coord).meters
                        if dist > 500:
                            loin_cafeiculteurs.append({
                                'CAFEICULTEUR_ID': cf['CAFEICULTEUR_ID'],
                                'NOM': cf['NOM'],
                                'PRENOM': cf['PRENOM'],
                                'LATITUDE': cf['LATITUDE'],
                                'LONGITUDE': cf['LONGITUDE'],
                                'DISTANCE_METRES': round(dist, 2)
                            })

                    if loin_cafeiculteurs:
                        item = {
                            'SITE_ID': site['SITE_ID'],
                            'SITE': site['SITE'],
                            'LATITUDE': site['LATITUDE'],
                            'LONGITUDE': site['LONGITUDE'],
                            'TYPE_SITE_ID': site['TYPE_SITE_ID'],
                            'CAFEICULTEURS_LOIN': loin_cafeiculteurs
                        }

                        if not first:
                            yield ','
                        else:
                            first = False

                        yield json.dumps(item)

                yield ']}'

            return StreamingHttpResponse(stream_data(), content_type='application/json')

        except Exception as e:
            error = {'error': str(e)}
            return StreamingHttpResponse(json.dumps(error), content_type='application/json', status=500)

class cafeiculteur_au_dela_de_500m_du_sdl_ctView(APIView):
    def get(self, request):
        try:
            _SITE = request.query_params.get('SITE_ID')
            if not _SITE:
                return Response({'error': 'SITE_ID est requis'}, status=status.HTTP_400_BAD_REQUEST)

            site = cafe_site.objects.filter(SITE_ID=_SITE).values(
                'SITE_ID', 'LATITUDE', 'LONGITUDE', 'SITE', 'TYPE_SITE_ID'
            ).first()

            if not site:
                return Response({'error': 'Site non trouvé'}, status=status.HTTP_404_NOT_FOUND)

            try:
                site_coord = (float(site['LATITUDE']), float(site['LONGITUDE']))
            except (ValueError, TypeError):
                return Response({'error': 'Coordonnées du site invalides'}, status=status.HTTP_400_BAD_REQUEST)

            cafeiculteurs = cafe_cafeiculteur.objects.filter(REFERENCE_ID=site['SITE_ID']).values(
                'CAFEICULTEUR_ID', 'NOM', 'PRENOM', 'LATITUDE', 'LONGITUDE'
            )

            loin_cafeiculteurs = []
            for cf in cafeiculteurs:
                try:
                    cf_coord = (float(cf['LATITUDE']), float(cf['LONGITUDE']))
                except (ValueError, TypeError):
                    continue

                dist = distance(site_coord, cf_coord).km
                if dist > 0.5:
                    loin_cafeiculteurs.append({
                        'CAFEICULTEUR_ID': cf['CAFEICULTEUR_ID'],
                        'NOM': cf['NOM'],
                        'PRENOM': cf['PRENOM'],
                        'LATITUDE': cf['LATITUDE'],
                        'LONGITUDE': cf['LONGITUDE'],
                        'DISTANCE_METRES': round(dist, 2)
                    })

            data = {
                'SITE_ID': site['SITE_ID'],
                'SITE': site['SITE'],
                'LATITUDE': site['LATITUDE'],
                'LONGITUDE': site['LONGITUDE'],
                'TYPE_SITE_ID': site['TYPE_SITE_ID'],
                'CAFEICULTEURS_LOIN': loin_cafeiculteurs
            }

            return Response(data, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
class get_site_View(APIView):
    def get(self, request):
        try:
            sites = cafe_site.objects.filter(TYPE_SITE_ID__in=[1,2]).values('SITE_ID', 'LATITUDE', 'LONGITUDE', 'SITE', 'TYPE_SITE_ID')
            return Response(sites, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class CafeSiteFilter(filters.FilterSet):
    # Filtre pour PROPRIETAIRE_SITE_ID différent de 1
    proprietaire_site_id_ne = filters.NumberFilter(field_name='PROPRIETAIRE_SITE_ID', lookup_expr='exact', exclude=True)

    class Meta:
        model = cafe_site
        fields = [
            "PROVINCE_ID",
            "COMMUNE_ID",
            "TYPE_SITE_ID",
            "PROPRIETAIRE_SITE_ID",
            "ZONE_ID",
            "COLINNE_ID",
            "SOUS_COLLINE_ID",
            "CONFIRM",
            "RT",
            "IS_DOUBLON"
        ]    
class cafe_siteAPIView(viewsets.ModelViewSet):
    queryset = cafe_site.objects.all().order_by('SITE')
    serializer_class_read=jointurecafe_siteSerializers
    # serializer_class_write = insertcafe_siteSerializers
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_class = CafeSiteFilter
    filterset_fields = ["PROVINCE_ID","COMMUNE_ID","TYPE_SITE_ID","PROPRIETAIRE_SITE_ID","ZONE_ID","COLINNE_ID","SOUS_COLLINE_ID","CONFIRM","RT","IS_DOUBLON"]
    search_fields =['RESPONSABLE','SITE','PROVINCE_ID__PROVINCE_NAME','COMMUNE_ID__COMMUNE_NAME','ZONE_ID__ZONE_NAME','SECTEUR','DEVICEID',]
    pagination_class = CustomPagination 
    
    
    # FONCTION POUR DECALER ENTRE LES SERIALIZERS
    def get_serializer_class(self):
        if self.request.method in ['GET', 'HEAD']:
            return self.serializer_class_read
        return self.serializer_class_write
    
    def paginate_queryset(self, queryset):
        if self.request.query_params.get('no_pagination', 'false').lower() == 'true':
            return None
        return super().paginate_queryset(queryset)
class CafeSiteCount_sdl_and_ctView(APIView):
    def get(self, request):
       
        site_counts = cafe_site.objects.filter(TYPE_SITE_ID__in=[1, 2]).values('TYPE_SITE_ID').annotate(
            count=Count('SITE_ID')
        ).order_by('TYPE_SITE_ID')
        
        sdl_count = 0
        ct_count = 0

        for item in site_counts:
            if item['TYPE_SITE_ID'] == 1:
                sdl_count = item['count']
            elif item['TYPE_SITE_ID'] == 2:
                ct_count = item['count']

        total_count = sdl_count + ct_count

        return Response({
            'sdl_count': sdl_count,
            'ct_count': ct_count,
            'total_count': total_count
        }, status=status.HTTP_200_OK)



class count_sdl_ct_and_cafeiculteurView(APIView):
    def get(self, request):
        RT = request.query_params.get('RT')
        if not RT:
            return Response({"message": "Le paramètre RT est manquant"}, status=status.HTTP_400_BAD_REQUEST)

        site_counts = cafe_site.objects.filter(TYPE_SITE_ID__in=[1, 2],CONFIRM=1, RT=RT).values('TYPE_SITE_ID').annotate(
            count=Count('SITE_ID')
        ).order_by('TYPE_SITE_ID')
        
        sdl_count = 0
        ct_count = 0
        for item in site_counts:
            if item['TYPE_SITE_ID'] == 1:
                sdl_count = item['count']
            elif item['TYPE_SITE_ID'] == 2:
                ct_count = item['count']

        total_sites = sdl_count + ct_count
        
        total_cafeiculteur = cafe_cafeiculteur.objects.filter(RT=RT).count()

        achat_totals = cafe_site_achat.objects.filter(RT=RT).aggregate(
            total_qte_a=Sum('QTE_A'),
            total_qte_b=Sum('QTE_B')
        )

        return Response({
            'sdl_count': sdl_count,
            'ct_count': ct_count,
            'total_sites': total_sites,
            'total_cafeiculteur': total_cafeiculteur,
            'total_qte_a': achat_totals['total_qte_a'] or 0,
            'total_qte_b': achat_totals['total_qte_b'] or 0,
        }, status=status.HTTP_200_OK)
    

class CafeSite_group_byView(APIView):
    def get(self, request, *args, **kwargs):
        # Filtrer les sites où TYPE_SITE_ID est 1 ou 2
        filtered_sites = cafe_site.objects.filter(TYPE_SITE_ID__in=[1,2])
        grouped_sites = filtered_sites.order_by('PROPRIETAIRE_SITE_ID')
        # Utiliser le serializer pour formater les données
        serializer = jointurecafe_siteSerializers(grouped_sites, many=True)
        return Response(serializer.data)

class SumParcheView(APIView):
    def get(self, request):
        total_parche = cafe_site.objects.aggregate(Sum('PARCHE'))['PARCHE__sum'] or 0
        total_parche_receptionne = cafe_site.objects.aggregate(Sum('PARCHE_RECEPTIONNE'))['PARCHE_RECEPTIONNE__sum'] or 0
        difference_ = total_parche - total_parche_receptionne
        return Response({'total_parche': total_parche, 'total_parche_receptionne': total_parche_receptionne, 'difference': difference_})


class NBSocieteView(APIView):
    def get(self, request):
        # Agrégation pour compter les sociétés par PROPRIETAIRE_SITE_ID
        result = (
            cafe_site.objects.filter(TYPE_SITE_ID=1)
            .values('PROPRIETAIRE_SITE_ID')
            .annotate(
                societe_count=Count('PROPRIETAIRE_SITE_ID'),
                proprietaire_nom=Count('PROPRIETAIRE_SITE_ID')  # Pour récupérer le nom
            )
            .annotate(
                proprietaire_nom=Count('PROPRIETAIRE_SITE_ID')
            )
        )

        # Récupérer les noms des propriétaires
        for item in result:
            proprietaire = cafe_site_proprio.objects.filter(PROPRIETAIRE_SITE_ID=item['PROPRIETAIRE_SITE_ID']).first()
            item['PROPRIETAIRE_SITE_DESCR'] = proprietaire.PROPRIETAIRE_SITE_DESCR if proprietaire else None

        # Formatage des résultats pour une réponse JSON
        response_data = [
            {
                'PROPRIETAIRE_SITE_ID': item['PROPRIETAIRE_SITE_ID'],
                'PROPRIETAIRE_SITE_DESCR': item.get('PROPRIETAIRE_SITE_DESCR'),
                'nombre_sdl': item['societe_count']
            }
            for item in result
        ]

        return Response(response_data)
    

@api_view(['GET'])
def get_sites_aggregated(request):
    type_id = request.query_params.get('TYPE')
    
    if type_id:
        sites = cafe_site.objects.filter(TYPE_SITE_ID=type_id,CONFIRM=1)
    else:
        sites = cafe_site.objects.all()
    
    achat_aggregations = cafe_site_achat.objects.values('SITE_ID').annotate(
        total_ca=Coalesce(Sum('QTE_A'), 0.0),
        total_cb=Coalesce(Sum('QTE_B'), 0.0),
        total_cab=Coalesce(Sum('QTE'), 0.0)
    )
    achat_map = {agg['SITE_ID']: agg for agg in achat_aggregations}
    
    cafeiculteur_counts = cafe_cafeiculteur.objects.values('REFERENCE_ID').annotate(
        total=Count('CAFEICULTEUR_ID')
    )
    cafeiculteur_map = {count['REFERENCE_ID']: count['total'] for count in cafeiculteur_counts}

    result = []
    for site in sites:
        site_id_ = site.SITE_ID
        achat_data = achat_map.get(site_id_, {
            'total_ca': 0,
            'total_cb': 0,
            'total_cab': 0
        })
        
        result.append({
            "SITE_ID": site_id_,
            "LATITUDE": site.LATITUDE,
            "LONGITUDE": site.LONGITUDE,
            "total_ca": achat_data['total_ca'],
            "total_cb": achat_data['total_cb'],
            "total_cab": achat_data['total_cab'],
            "total_cafeiculteur": cafeiculteur_map.get(site_id_, 0)
        })

    return Response(result)


@api_view(['GET'])
def get_sites(request):
    try:
        type_site = request.query_params.get('TYPE')
        confirm = request.query_params.get('CONFIRM')
        
        # Construction dynamique des filtres
        filters = Q()
        if type_site:
            filters &= Q(TYPE_SITE_ID=type_site)
        if confirm:
            filters &= Q(CONFIRM=confirm)

        sites = cafe_site.objects.filter(filters).values(
            "SITE_ID", 
            "LONGITUDE", 
            "LATITUDE",
            "CONFIRM"
        )
        
        return Response(sites)
    
    except Exception as e:
        return Response(
            {"error": f"Une erreur est survenue : {str(e)}"},
            status=500
        )


class SDLCTByRegion(APIView):
    def get(self, request):
        query = """
           SELECT 
    cr."REGION_DESCR",
    cr."REGION_ID",
    COUNT(cs."SITE_ID") AS nombre_de_sdl
FROM cafe_site cs
LEFT JOIN cafe_region cr 
    ON cs."RT" = cr."REGION_ID"
WHERE cs."TYPE_SITE_ID" IN (1, 2) AND cs."CONFIRM" = 1 AND cr."REGION_ID" IS NOT NULL
GROUP BY cr."REGION_DESCR", cr."REGION_ID"
ORDER BY nombre_de_sdl DESC;
        """

        with connection.cursor() as cursor:
            cursor.execute(query)
            results = cursor.fetchall()

        return Response(results, status=status.HTTP_200_OK)


class FilterSiteAchatByCafeiculteur(APIView):
    pagination_class = CustomPagination

    def get(self, request):
        is_exist = request.query_params.get("is_exist")

        if is_exist is None:
            return Response({"detail": "Paramètre 'is_exist' requis (true ou false)."}, status=status.HTTP_400_BAD_REQUEST)

        is_exist = is_exist.lower() == 'true'

        with connection.cursor() as cursor:
            if is_exist:
                cursor.execute("""
                    SELECT 
                        achat.*, 
                        site."TEL_RESPONSABLE", 
                        site."EMAIL_RESPONSABLE",
                        site."SITE" AS site_name, 
                        site."RESPONSABLE"
                    FROM public.cafe_site_achat achat
                    JOIN cafe_cafeiculteur cf 
                        ON cf."CODE" = achat."CODE_CAFEICULTEUR"
                    LEFT JOIN cafe_site site 
                        ON site."SITE_ID" = achat."SITE_ID"
                """)
            else:
                cursor.execute("""
                    SELECT 
                        achat.*, 
                        site."TEL_RESPONSABLE", 
                        site."EMAIL_RESPONSABLE",
                        site."SITE" AS site_name,
                        site."RESPONSABLE"
                    FROM public.cafe_site_achat achat
                    LEFT JOIN cafe_cafeiculteur cf 
                        ON cf."CODE" = achat."CODE_CAFEICULTEUR"
                    LEFT JOIN cafe_site site 
                        ON site."SITE_ID" = achat."SITE_ID"
                    WHERE cf."CODE" IS NULL
                """)

            columns = [col[0] for col in cursor.description]
            results = [dict(zip(columns, row)) for row in cursor.fetchall()]

        paginator = self.pagination_class()
        paginated_results = paginator.paginate_queryset(results, request)
        return paginator.get_paginated_response(paginated_results)

# class FilterSiteAchatByCafeiculteur(APIView):
#     def get(self, request):
#         is_exist = request.query_params.get("is_exist")

#         if is_exist is None:
#             return Response({"detail": "Paramètre 'is_exist' requis (true ou false)."}, status=status.HTTP_400_BAD_REQUEST)

#         is_exist = is_exist.lower() == 'true'

#         with connection.cursor() as cursor:
#             if is_exist:
#                 cursor.execute("""
#                     SELECT 
#                         achat.*, 
#                         site."TEL_RESPONSABLE", 
#                         site."EMAIL_RESPONSABLE",
#                         site."SITE" AS site_name, 
#                         site."RESPONSABLE"
#                     FROM public.cafe_site_achat achat
#                     JOIN cafe_cafeiculteur cf 
#                         ON cf."CODE" = achat."CODE_CAFEICULTEUR"
#                     LEFT JOIN cafe_site site 
#                         ON site."SITE_ID" = achat."SITE_ID"
#                 """)
#             else:
#                 cursor.execute("""
#                     SELECT 
#                         achat.*, 
#                         site."TEL_RESPONSABLE", 
#                         site."EMAIL_RESPONSABLE",
#                         site."SITE" AS site_name,
#                         site."RESPONSABLE"
#                     FROM public.cafe_site_achat achat
#                     LEFT JOIN cafe_cafeiculteur cf 
#                         ON cf."CODE" = achat."CODE_CAFEICULTEUR"
#                     LEFT JOIN cafe_site site 
#                         ON site."SITE_ID" = achat."SITE_ID"
#                     WHERE cf."CODE" IS NULL
#                 """)

#             columns = [col[0] for col in cursor.description]
#             results = [dict(zip(columns, row)) for row in cursor.fetchall()]

#         return Response(results, status=status.HTTP_200_OK)



    # def get(self, request):
    #     is_exist = request.query_params.get("is_exist")

    #     if is_exist is None:
    #         return Response({"detail": "Paramètre 'is_exist' requis (true ou false)."}, status=status.HTTP_400_BAD_REQUEST)

    #     is_exist = is_exist.lower() == 'true'

    #     with connection.cursor() as cursor:
    #         if is_exist:
    #             # Requête INNER JOIN (avec correspondance dans cafe_cafeiculteur)
    #             cursor.execute("""
    #                 SELECT cafe_site_achat.* 
    #                 FROM public.cafe_site_achat 
    #                 JOIN cafe_cafeiculteur cf 
    #                 ON cf."CODE" = cafe_site_achat."CODE_CAFEICULTEUR"
    #             """)
    #         else:
    #             # Requête LEFT JOIN sans correspondance (inverse)
    #             cursor.execute("""
    #                 SELECT cafe_site_achat.*
    #                 FROM public.cafe_site_achat 
    #                 LEFT JOIN cafe_cafeiculteur cf 
    #                 ON cf."CODE" = cafe_site_achat."CODE_CAFEICULTEUR"
    #                 WHERE cf."CODE" IS NULL
    #             """)

    #         columns = [col[0] for col in cursor.description]
    #         results = [dict(zip(columns, row)) for row in cursor.fetchall()]

    #     return Response(results, status=status.HTTP_200_OK)
    
    
# class FilterSiteAchatByCafeiculteur(APIView):
#     def get(self, request):
#         is_exist = request.query_params.get("is_exist")

#         if is_exist is None:
#             return Response({"detail": "Paramètre 'is_exist' requis (true ou false)."}, status=status.HTTP_400_BAD_REQUEST)

#         is_exist = is_exist.lower() == 'true'

#         with connection.cursor() as cursor:
#             if is_exist:
#                 # Requête INNER JOIN (avec correspondance dans cafe_cafeiculteur)
#                 cursor.execute("""
#                     SELECT * 
#                     FROM public.cafe_site_achat 
#                     JOIN cafe_cafeiculteur cf 
#                     ON cf."CODE" = cafe_site_achat."CODE_CAFEICULTEUR"
#                 """)
#             else:
#                 # Requête LEFT JOIN sans correspondance (inverse)
#                 cursor.execute("""
#                     SELECT cafe_site_achat.*
#                     FROM public.cafe_site_achat 
#                     LEFT JOIN cafe_cafeiculteur cf 
#                     ON cf."CODE" = cafe_site_achat."CODE_CAFEICULTEUR"
#                     WHERE cf."CODE" IS NULL
#                 """)

#             columns = [col[0] for col in cursor.description]
#             results = [dict(zip(columns, row)) for row in cursor.fetchall()]

#         return Response(results, status=status.HTTP_200_OK)
    

class CountSiteAchatByCafeiculteur(APIView):
    def get(self, request):
        is_exist = request.query_params.get("is_exist")

        if is_exist is None:
            return Response(
                {"detail": "Paramètre 'is_exist' requis (true ou false)."},
                status=status.HTTP_400_BAD_REQUEST
            )

        is_exist = is_exist.lower() == 'true' 

        # Définir la requête en fonction de is_exist
        query = """
            SELECT COUNT(*) 
            FROM public.cafe_site_achat 
            JOIN cafe_cafeiculteur cf 
            ON cf."CODE" = cafe_site_achat."CODE_CAFEICULTEUR"
        """ if is_exist else """
            SELECT COUNT(*) 
            FROM public.cafe_site_achat 
            LEFT JOIN cafe_cafeiculteur cf 
            ON cf."CODE" = cafe_site_achat."CODE_CAFEICULTEUR"
            WHERE cf."CODE" IS NULL
        """

        with connection.cursor() as cursor:
            cursor.execute(query)
            count = cursor.fetchone()[0]
        return Response({"count": count}, status=status.HTTP_200_OK)
    
    
    

