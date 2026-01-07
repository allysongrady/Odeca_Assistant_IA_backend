from .models import *
from .serialisers import *
from rest_framework import viewsets
from rest_framework.views import APIView
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Count, Q, Sum,F, OuterRef, Subquery, Value, ExpressionWrapper, DateTimeField, FloatField, Case, When
from rest_framework.exceptions import ValidationError

from datetime import date , datetime
import datetime
from datetime import time
from datetime import timedelta, timezone
from django.db.models.functions import ExtractHour, TruncDate,Coalesce,Concat
from rest_framework import status
from rest_framework.decorators import api_view , permission_classes
from rest_framework.permissions import AllowAny,IsAuthenticated
from rest_framework.response import Response
# from localisation_app.modules.communes.models import syst_communes     
# from localisation_app.modules.zones.models import syst_zones
# from localisation_app.modules.collines.models import syst_collines
# from localisation_app.modules.syst_sous_colline.models import syst_sous_colline
from cafe_app.modules.cafe_site.models import cafe_site
from cafe_app.modules.cafe_site_proprio.models import cafe_site_proprio
from django.db import connection
from rest_framework.filters import SearchFilter
from rest_framework.pagination import PageNumberPagination
from cafe_app.modules.cafe_site_achat.models import cafe_site_achat
from cafe_app.modules.cafe_cafeiculteur.serialisers import jointurecafe_cafeiculteurSerializers
# from localisation_app.modules.provinces.models import syst_provinces


class CustomPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100

class filtrer_banque_mobile_cafeiculteurView(APIView):
    def get(self, request):
        query_param = request.query_params.get('query', None)

        if query_param == '1':
            queryset = cafe_cafeiculteur.objects.filter(BANQUE__isnull=False).exclude(BANQUE='')
        elif query_param == '2':
            queryset = cafe_cafeiculteur.objects.filter(TELEPHONE_PAIEMENT__isnull=False).exclude(TELEPHONE_PAIEMENT='')
        elif query_param == '3':
            queryset = cafe_cafeiculteur.objects.filter(Q(BANQUE__isnull=True) | Q(BANQUE=''),Q(TELEPHONE_PAIEMENT__isnull=True) | Q(TELEPHONE_PAIEMENT=''))
        else:
            return Response({"detail": "Paramètre 'query' invalide ou manquant (valeurs acceptées: 1(avec BANQUE), 2(avec TELEPHONE_PAIEMENT), 3(sans BANQUE et TELEPHONE_PAIEMENT)). "}, status=status.HTTP_400_BAD_REQUEST)

        paginator = CustomPagination()
        paginated_queryset = paginator.paginate_queryset(queryset, request)
        serializer = jointurecafe_cafeiculteurSerializers(paginated_queryset, many=True)
        return paginator.get_paginated_response(serializer.data)
    
class filtrer_telephone_cafeiculteurView(APIView):
    def get(self, request):
        query_param = request.query_params.get('query', None)

        if query_param == '1':
            queryset = cafe_cafeiculteur.objects.filter(TELEPHONE__isnull=False).exclude(TELEPHONE='')
        elif query_param == '2':
            queryset = cafe_cafeiculteur.objects.filter(Q(TELEPHONE__isnull=True) | Q(TELEPHONE=''))

        else:
            return Response({"detail": "Paramètre 'query' invalide ou manquant (valeurs acceptées: 1(avec TELEPHONE), 2(sans TELEPHONE)). "}, status=status.HTTP_400_BAD_REQUEST)

        paginator = CustomPagination()
        paginated_queryset = paginator.paginate_queryset(queryset, request)
        serializer = jointurecafe_cafeiculteurSerializers(paginated_queryset, many=True)
        return paginator.get_paginated_response(serializer.data)

class CafeSiteAchatNonRegisteredView(APIView):
    pagination_class = CustomPagination

    def get(self, request):
        registered_codes = cafe_cafeiculteur.objects.values('CODE')
        
        non_registered_achats = cafe_site_achat.objects.exclude(
            CODE_CAFEICULTEUR__in=Subquery(registered_codes)
        ).values(
            'ACHAT_ID',
            'CODE_CAFEICULTEUR',
            'QTE_A',
            'QTE_B',
            'DATE_ACHAT',
            'PROVINCE_ID',
            'COMMUNE_ID',
            'ZONE_ID',
            'COLLINE_ID',
            'NOM_CAFEICULTEUR'
        ).order_by('CODE_CAFEICULTEUR', 'ACHAT_ID')
        paginator = self.pagination_class()
        paginated_results = paginator.paginate_queryset(non_registered_achats, request)

        return paginator.get_paginated_response(paginated_results)

def validate_dates(date_start, date_end):
    """Valide que les dates sont au format YYYY-MM-DD."""
    try:
        if date_start:
            datetime.strptime(date_start, '%Y-%m-%d')
        if date_end:
            datetime.strptime(date_end, '%Y-%m-%d')
    except ValueError:
        raise ValidationError("Format de date invalide. Utilisez YYYY-MM-DD")      

class SumQuantitiesByCafeiculteurView(APIView):
    def get(self, request):
        code_cafeiculteur = request.query_params.get("code")
        date_start = request.query_params.get("date_start")
        date_end = request.query_params.get("date_end")

        if not code_cafeiculteur:
            return Response({"detail": "Paramètre 'code' requis."},status=status.HTTP_400_BAD_REQUEST)
        try:
            query = """
                SELECT SUM("QTE_A") AS "CERISE_A", SUM("QTE_B") AS "CERISE_B"
                FROM public.cafe_site_achat
                WHERE "CODE_CAFEICULTEUR" = %s
            """
            params = [code_cafeiculteur]
            if date_start and date_end:
                try:
                    validate_dates(date_start, date_end)
                    query += ' AND "DATE_ACHAT" BETWEEN %s AND %s'
                    params.extend([date_start, date_end])
                except ValidationError as e:
                    return Response({"error": str(e)},status=status.HTTP_400_BAD_REQUEST)

            with connection.cursor() as cursor:
                cursor.execute(query, params)
                row = cursor.fetchone()

                result = {
                    "CERISE_A": float(row[0]) if row[0] is not None else 0.0,
                    "CERISE_B": float(row[1]) if row[1] is not None else 0.0
                }

            return Response(result, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)},status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
        
class CafeSiteManagerAPIView(APIView):
    # permission_classes = [AllowAny]  # Changez ceci si nécessaire

    def get(self, request):
        site_summary = self.get_site_summary()
        return Response(site_summary)

    def get_site_summary(self):
        return (
            cafe_site.objects
            .filter(CONFIRM=True)
            .exclude(SITE__isnull=True)
            .annotate(
                respo_affiche=Concat('RESPONSABLE', Value(' ('), 'SITE', Value(')'))
            )
            .annotate(
                nombre_cafeiculteurs=Count('caf', distinct=True),
                nbre_achat=Count('cafe_site_achat', distinct=True)
            )
            .values('SITE_ID', 'respo_affiche', 'nombre_cafeiculteurs', 'nbre_achat')
            .order_by('SITE')
        )


class CafeiculteurDuplicatesWithBirthDateView(APIView):
    pagination_class = CustomPagination
    def get(self, request):
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT 
                        "NOM", 
                        "PRENOM", 
                        "CNI", 
                        COUNT(*) as "NB_FOIS",
                        ARRAY_AGG("CAFEICULTEUR_ID") as "IDS",
                        ARRAY_AGG("DATE_NAISSANCE") as "DATES_NAISSANCE"
                    FROM cafe_cafeiculteur
                    GROUP BY "NOM", "PRENOM", "CNI"
                    HAVING COUNT(*) > 1
                    ORDER BY "NB_FOIS" DESC
                """)
                columns = [col[0] for col in cursor.description]
                results = [
                    dict(zip(columns, row))
                    for row in cursor.fetchall()
                ]
            
            paginator = self.pagination_class()
            paginated_results = paginator.paginate_queryset(results, request)
            return paginator.get_paginated_response({'count': len(results),'results': paginated_results})
            
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
class ShortNameCafeiculteurView(APIView):
    pagination_class = CustomPagination

    def get(self, request):
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT * 
                    FROM cafe_cafeiculteur
                    WHERE LENGTH(TRIM("NOM")) IN (1, 2)
                       OR LENGTH(TRIM("PRENOM")) IN (1, 2)
                """)
                columns = [col[0] for col in cursor.description]
                results = [dict(zip(columns, row)) for row in cursor.fetchall()]
            
            paginator = self.pagination_class()
            paginated_results = paginator.paginate_queryset(results, request)

            return paginator.get_paginated_response({
                'count': len(results),
                'results': paginated_results
            })
        
        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
            
            
class CafeiculteursUnderFiveView(APIView):
    pagination_class = CustomPagination

    def get(self, request):
        try:
            with connection.cursor() as cursor:
                # Requête unique avec CTE pour obtenir le compte et la liste
                cursor.execute("""
                    WITH filtered_cafeiculteurs AS (
                        SELECT *
                        FROM cafe_cafeiculteur
                        WHERE AGE("DATE_NAISSANCE") < INTERVAL '5 years'
                    )
                    SELECT 
                        (SELECT COUNT(*) FROM filtered_cafeiculteurs) AS nb_cafeiculteurs_moins_5_ans,
                        fc.*
                    FROM filtered_cafeiculteurs fc
                """)
                columns = [col[0] for col in cursor.description]
                results = []
                count = 0
                for row in cursor.fetchall():
                    count = row[0]  # Le premier champ est nb_cafeiculteurs_moins_5_ans
                    # Les champs restants correspondent aux colonnes de cafe_cafeiculteur
                    result = dict(zip(columns[1:], row[1:]))
                    results.append(result)
            
            # Application de la pagination sur la liste
            paginator = self.pagination_class()
            paginated_results = paginator.paginate_queryset(results, request)
            
            # Sérialisation des résultats avec le compte
            return paginator.get_paginated_response({
                'count': count,
                'results': paginated_results
            })
        
        except Exception as e:
            return Response({"error": str(e)},status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
        
class InvalidDeviceIdView(APIView):
    def get(self, request):
        device_id = request.query_params.get("device_id")

        if not device_id:
            return Response(
                {"detail": "Paramètre 'device_id' requis."},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT DISTINCT sa."DEVICE_ID", sa."SITE_ID"
                    FROM public.cafe_site_achat sa
                    LEFT JOIN public.cafe_site cs 
                        ON sa."DEVICE_ID" = cs."DEVICEID"
                    WHERE cs."DEVICEID" IS NULL 
                        AND sa."DEVICE_ID" = %s
                """, [device_id])
                
                columns = [col[0] for col in cursor.description]
                results = [dict(zip(columns, row)) for row in cursor.fetchall()]
            
            return Response(results, status=status.HTTP_200_OK)
        
        except Exception as e:
            return Response({"error": str(e)},status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        

class AllInvalidDeviceIdsView(APIView):
    pagination_class = CustomPagination  # Ajout de la pagination

    def get(self, request):
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT DISTINCT sa."DEVICE_ID"
                    FROM public.cafe_site_achat sa
                    LEFT JOIN public.cafe_site cs 
                        ON sa."DEVICE_ID" = cs."DEVICEID"
                    WHERE cs."DEVICEID" IS NULL
                """)
                
                columns = [col[0] for col in cursor.description]
                results = [dict(zip(columns, row)) for row in cursor.fetchall()]

            paginator = self.pagination_class()
            paginated_results = paginator.paginate_queryset(results, request)
            
            return paginator.get_paginated_response({
                'count': len(results),  # Total sans pagination
                'results': paginated_results
            })

        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class CafeiculteursSansTelView(APIView):
    def get(self, request):
        only_count = request.query_params.get("count")
        queryset = cafe_cafeiculteur.objects.filter(Q(TELEPHONE__isnull=True) | Q(TELEPHONE=''))
        if only_count is not None:
            return Response({"count": queryset.count()}, status=status.HTTP_200_OK)

        data = queryset.values("CAFEICULTEUR_ID", "NOM", "PRENOM","DATE_NAISSANCE","SEXE","CODE")

        paginator = PageNumberPagination()
        paginator.page_size = 10
        paginator.page_size_query_param = 'page_size'
        paginator.max_page_size = 100
        paginated_data = paginator.paginate_queryset(data, request)
        return paginator.get_paginated_response(paginated_data)
    
class cafe_site_sans_nomView(APIView):
    def get(self, request):
        only_count = request.query_params.get("count")
        queryset = cafe_site.objects.filter(Q(RESPONSABLE__isnull=True) | Q(RESPONSABLE=''))
        if only_count is not None:
            return Response({"count": queryset.count()}, status=status.HTTP_200_OK)
        data = queryset.values("SITE_ID", "SITE")

        paginator = PageNumberPagination()
        paginator.page_size = 10
        paginator.page_size_query_param = 'page_size'
        paginator.max_page_size = 100
        paginated_data = paginator.paginate_queryset(data, request)
        return paginator.get_paginated_response(paginated_data)
class SiteAchatDuplicatesView(APIView):
    pagination_class = CustomPagination

    def get(self, request):
        try:
            # Exécution de la requête SQL
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT "QTE_A", "QTE_B", "DATE_ACHAT", "CODE_CAFEICULTEUR", COUNT(*) AS NBRE_FOIS,
                    ARRAY_AGG("ACHAT_ID") AS "IDS"
                    FROM public.cafe_site_achat
                    GROUP BY "QTE_A", "QTE_B", "DATE_ACHAT", "CODE_CAFEICULTEUR"
                    HAVING COUNT(*) > 1
                    ORDER BY NBRE_FOIS DESC
                """)
                # Récupération des résultats
                columns = [col[0] for col in cursor.description]
                results = [
                    dict(zip(columns, row))
                    for row in cursor.fetchall()
                ]

            paginator = self.pagination_class()
            paginated_results = paginator.paginate_queryset(results, request)
            
            return paginator.get_paginated_response({
                'count': len(results),
                'results': paginated_results
            })
            
        except Exception as e:
            return Response({
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)       
        
class CountAfter18hAPIView(APIView):
    def get(self, request):
        choice = request.query_params.get("choice")
        only_count = request.query_params.get("count")
        
        if choice is None or choice not in ['1', '2', '3']:
            return Response({"message": "veuillez renseigner le choix : 1.cafeiculteur, 2.site_achat, 3.cafe_site"}, status=status.HTTP_400_BAD_REQUEST)

        # Cas 1 : cafe_cafeiculteur
        if choice == '1':
            queryset = cafe_cafeiculteur.objects.filter(DATE_INSERTION__time__gt=time(16, 0))
            if only_count is not None:
                return Response({"count": queryset.count()}, status=status.HTTP_200_OK)
            data = queryset.values("CAFEICULTEUR_ID", "NOM", "PRENOM")
            paginator = PageNumberPagination()
            paginator.page_size = 10
            paginator.page_size_query_param = 'page_size'
            paginator.max_page_size = 100
            paginated_data = paginator.paginate_queryset(data, request)
            return paginator.get_paginated_response(paginated_data)

        # Cas 2 : cafe_site_achat
        elif choice == '2':
            queryset = cafe_site_achat.objects.filter(DATE_INSERTION__time__gt=time(16, 0))
            if only_count is not None:
                return Response({"count": queryset.count()}, status=status.HTTP_200_OK)
            data = queryset.values("ACHAT_ID", "CODE_CAFEICULTEUR", "NOM_CAFEICULTEUR")
            paginator = PageNumberPagination()
            paginator.page_size = 10
            paginator.page_size_query_param = 'page_size'
            paginator.max_page_size = 100
            paginated_data = paginator.paginate_queryset(data, request)
            return paginator.get_paginated_response(paginated_data)

        # Cas 3 : cafe_site
        else:
            queryset = cafe_site.objects.filter(DATE_INSERTION__time__gt=time(16, 0))
            if only_count is not None:
                return Response({"count": queryset.count()}, status=status.HTTP_200_OK)
            data = queryset.values("SITE_ID", "SITE")
            paginator = PageNumberPagination()
            paginator.page_size = 10
            paginator.page_size_query_param = 'page_size'
            paginator.max_page_size = 100
            paginated_data = paginator.paginate_queryset(data, request)
            return paginator.get_paginated_response(paginated_data)
        
class IdentificationDuplicatesView(APIView):
    pagination_class = CustomPagination

    def get(self, request):
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT 
                        "SITE", 
                        "PROPRIETAIRE_SITE_ID", 
                        "PROVINCE_ID", 
                        "RESPONSABLE", 
                        COUNT(*) AS DOUBLONS,
                        ARRAY_AGG("SITE_ID") AS "IDS"  -- Ajout des IDs agrégés
                    FROM public.cafe_site
                    GROUP BY "SITE", "PROPRIETAIRE_SITE_ID", "PROVINCE_ID", "RESPONSABLE"
                    HAVING COUNT(*) > 1
                    ORDER BY DOUBLONS DESC
                """)
                columns = [col[0] for col in cursor.description]
                results = [dict(zip(columns, row)) for row in cursor.fetchall()]

            paginator = self.pagination_class()
            paginated_results = paginator.paginate_queryset(results, request)
            
            return paginator.get_paginated_response({
                'count': len(results),
                'results': paginated_results
            })
            
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)                    
                  

@api_view(['GET'])
# @permission_classes([IsAuthenticated])
def get_cafeiculteurs(request):
    try:
        cafeiculteur = cafe_cafeiculteur.objects.values("CAFEICULTEUR_ID","LONGITUDE","LATITUDE")
        return Response(cafeiculteur)
    except Exception as e:
        return Response({"error": str(e)}, status=500)


class CafeSiteManager_allAPIView(APIView):
    def get(self, request, *args, **kwargs):
        # Récupérer l'ID de province à partir des paramètres de requête, avec 1 comme valeur par défaut
        province_id = request.query_params.get('PROVINCE_ID', 7)
        result=[]
        sql = """
                SELECT 
            cs."SITE_ID",
            cs."SITE" AS site_name,
            cs."TYPE_SITE_ID",
            cs."RESPONSABLE",cs."PROVINCE_ID",
            COALESCE(cc.nb_cafeiculteur, 0) AS nb_cafeiculteur,
            COALESCE(ca.nb_achat, 0) AS nb_achat
        FROM 
            cafe_site cs
        LEFT JOIN (
            SELECT 
                "REFERENCE_ID", 
                COUNT(*) AS nb_cafeiculteur
            FROM cafe_cafeiculteur 
            GROUP BY "REFERENCE_ID"
        ) cc ON cs."SITE_ID" = cc."REFERENCE_ID"
        LEFT JOIN (
            SELECT 
                "SITE_ID", 
                COUNT(*) AS nb_achat
            FROM cafe_site_achat 
            GROUP BY "SITE_ID"
        ) ca ON cs."SITE_ID" = ca."SITE_ID"
        WHERE cs."PROVINCE_ID" = %s
        ORDER BY 
            cs."SITE" ASC;
        """

        with connection.cursor() as cursor:
            cursor.execute(sql, [province_id])  # Passer province_id comme paramètre
            cols = [col[0] for col in cursor.description]
            rows = [
                dict(zip(cols, row))
                for row in cursor.fetchall()
            ]
        result.append(rows) 
        get_all_cafe_site_achat_by_province=cafe_site_achat.objects.filter(PROVINCE_ID=province_id)
        nb_cafe_site_achat=get_all_cafe_site_achat_by_province.count()
        
        cafe_site_achat_list = []
        result=[]
        get_all_cafe_cafeiculteur_by_province=cafe_cafeiculteur.objects.filter(PROVINCE_ID=province_id)
        nb_cafe_culteur=get_all_cafe_cafeiculteur_by_province.count()
        
        site_ids = cafe_site.objects.filter(PROVINCE_ID=province_id).values('SITE_ID')

        get_all_cafe_site_achat_by_province_ = (
            cafe_site.objects
            .filter(PROVINCE_ID=province_id)  # Filtrer par PROVINCE_ID
            .annotate(
                total_QTE_A=Coalesce(
                    Subquery(
                        cafe_site_achat.objects
                        .filter(SITE_ID=OuterRef('SITE_ID'))
                        .values('SITE_ID')
                        .annotate(total=Sum('QTE_A', output_field=FloatField()))  # Spécifiez le type ici
                        .values('total')[:1]
                    ),
                    Value(0.0)  # Utilisez un float pour correspondre au type
                ),
                total_QTE_B=Coalesce(
                    Subquery(
                        cafe_site_achat.objects
                        .filter(SITE_ID=OuterRef('SITE_ID'))
                        .values('SITE_ID')
                        .annotate(total=Sum('QTE_B', output_field=FloatField()))  # Spécifiez le type ici
                        .values('total')[:1]
                    ),
                    Value(0.0)
                ),
                total_QTE=Coalesce(
                    Subquery(
                        cafe_site_achat.objects
                        .filter(SITE_ID=OuterRef('SITE_ID'))
                        .values('SITE_ID','')
                        .annotate(total=Sum(F('QTE_A') + F('QTE_B'), output_field=FloatField()))  # Spécifiez le type ici
                        .values('total')[:1]
                    ),
                    Value(0.0)
                )
            )
        )

        # Convertir le queryset en liste si nécessaire
        cafe_site_achat_list = list(
        get_all_cafe_site_achat_by_province_.values(
            "SITE_ID", 
            "SITE_ID__SITE",  # Assurez-vous que le champ SITE est correct
            "total_QTE_A", 
            "total_QTE_B", 
            "total_QTE"
        )
    )

        return Response({
            "nb_cafe_site_achat": nb_cafe_site_achat,
            "nb_cafe_cafeiculteur": nb_cafe_culteur,
            "cafe_site_list": rows,
            "cafe_site_achat_list": cafe_site_achat_list,
            # "cafe_cafeiculteur_list": cafe_cafeiculteur_list,
            # "cafe_site_achat_list": cafe_site_achat_list,
            # "cafe_cafeiculteur_list": cafe_cafeiculteur_list,
        })


@api_view(['GET'])
def get_sdl_verified_details_by_province_id(request):
    province_id = request.query_params.get('PROVINCE_ID')
    if not province_id:
        return Response({"error": "Province ID is required"}, status=status.HTTP_400_BAD_REQUEST)

    # Récupérer les sites SDL vérifiés pour la province donnée
    sdl_verified_sites = cafe_site.objects.filter(PROVINCE_ID=province_id, TYPE_SITE_ID=1, CONFIRM=1)

    # Détails des sites SDL vérifiés
    sdl_verified_details = list(sdl_verified_sites.values(
        'SITE_ID', 
        'SITE', 
        'DATE_INSERTION', 
        'LIEU_DESTINATION', 
        'NIF', 
        'RC', 
        'ADRESS_TEL', 
        'TEL_RESPONSABLE', 
        'RESPONSABLE', 
        'SECTEUR', 
        'CNI', 
        'EMAIL_RESPONSABLE', 
        'PROVINCE_ID__PROVINCE_NAME',
        'COMMUNE_ID__COMMUNE_NAME',
        'ZONE_ID__ZONE_NAME',
        'TYPE_SITE_ID__TYPE_SITE_DESCR',
        'PROPRIETAIRE_SITE_ID__PROPRIETAIRE_SITE_DESCR'
    ))

    return Response(sdl_verified_details)

@api_view(['GET'])
def get_sdl_non_verified_details_by_province_id(request):
    province_id = request.query_params.get('PROVINCE_ID')
    if not province_id:
        return Response({"error": "Province ID is required"}, status=status.HTTP_400_BAD_REQUEST)

    # Récupérer les sites SDL non vérifiés pour la province donnée
    sdl_non_verified_sites = cafe_site.objects.filter(PROVINCE_ID=province_id, TYPE_SITE_ID=1, CONFIRM=0)

    # Détails des sites SDL non vérifiés
    sdl_non_verified_details = list(sdl_non_verified_sites.values('SITE_ID', 'SITE', 'DATE_INSERTION','LIEU_DESTINATION','NIF','RC','ADRESS_TEL','TEL_RESPONSABLE','RESPONSABLE','SECTEUR','CNI','EMAIL_RESPONSABLE'))
    return Response(sdl_non_verified_details)

@api_view(['GET'])
#ct_verified_details  
def get_ct_verified_details_by_province_id(request):
    province_id = request.query_params.get('PROVINCE_ID')
    if not province_id:
        return Response({"error": "Province ID is required"}, status=status.HTTP_400_BAD_REQUEST)

    # Récupérer les sites CT vérifiés pour la province donnée
    ct_verified_sites = cafe_site.objects.filter(PROVINCE_ID=province_id, TYPE_SITE_ID=2, CONFIRM=1)

    # Détails des sites CT vérifiés
    ct_verified_details = list(ct_verified_sites.values('SITE_ID', 'SITE', 'DATE_INSERTION','LIEU_DESTINATION','NIF','RC','ADRESS_TEL','TEL_RESPONSABLE','RESPONSABLE','SECTEUR','CNI','EMAIL_RESPONSABLE'))

    return Response(ct_verified_details)
    
#ct_non_verified_details
@api_view(['GET'])
def get_ct_non_verified_details_by_province_id(request):
    province_id = request.query_params.get('PROVINCE_ID')
    if not province_id:
        return Response({"error": "Province ID is required"}, status=status.HTTP_400_BAD_REQUEST)

    # Récupérer les sites CT non vérifiés pour la province donnée
    ct_non_verified_sites = cafe_site.objects.filter(PROVINCE_ID=province_id, TYPE_SITE_ID=2, CONFIRM=0)

    # Détails des sites CT non vérifiés
    ct_non_verified_details = list(ct_non_verified_sites.values('SITE_ID', 'SITE', 'DATE_INSERTION','LIEU_DESTINATION','NIF','RC','ADRESS_TEL','TEL_RESPONSABLE','RESPONSABLE','SECTEUR','CNI','EMAIL_RESPONSABLE'))

    return Response(ct_non_verified_details)


class Nombre_sdl_ct_propriosPIView(APIView):
    pagination_class = CustomPagination
    def get(self, request, *args, **kwargs):
        # Get all provinces
        proprios = cafe_site_proprio.objects.all()
        results = []

        results = []

        for proprio in proprios:
            # Récupérer les sites SDL vérifiés
            sdl_verified_sites = cafe_site.objects.filter(PROPRIETAIRE_SITE_ID=proprio, TYPE_SITE_ID=1, CONFIRM=1)
            sdl_non_verified_sites = cafe_site.objects.filter(PROPRIETAIRE_SITE_ID=proprio, TYPE_SITE_ID=1, CONFIRM=0)

            # Récupérer les sites CT vérifiés
            ct_verified_sites = cafe_site.objects.filter(PROPRIETAIRE_SITE_ID=proprio, TYPE_SITE_ID=2, CONFIRM=1)
            ct_non_verified_sites = cafe_site.objects.filter(PROPRIETAIRE_SITE_ID=proprio, TYPE_SITE_ID=2, CONFIRM=0)

            # Append results for the current proprietor
            results.append({
                'PROPRIETAIRE_SITE_ID': proprio.PROPRIETAIRE_SITE_ID,
                'PROPRIETAIRE_SITE_DESCR': proprio.PROPRIETAIRE_SITE_DESCR,  # Assuming you have a field for site description
                'sdl_verified_count': sdl_verified_sites.count(),
                # 'sdl_verified_details': list(sdl_verified_sites.values('RESPONSABLE', 'SITE', 'TEL_RESPONSABLE')),
                'sdl_non_verified_count': sdl_non_verified_sites.count(),
                # 'sdl_non_verified_details': list(sdl_non_verified_sites.values('RESPONSABLE', 'SITE', 'TEL_RESPONSABLE')),
                'ct_verified_count': ct_verified_sites.count(),
                # 'ct_verified_details': list(ct_verified_sites.values('RESPONSABLE', 'SITE', 'TEL_RESPONSABLE')),
                'ct_non_verified_count': ct_non_verified_sites.count(),
                # 'ct_non_verified_details': list(ct_non_verified_sites.values('RESPONSABLE', 'SITE', 'TEL_RESPONSABLE')),
            })

        # Pagination
        paginator = self.pagination_class()
        paginated_results = paginator.paginate_queryset(results, request)
        return paginator.get_paginated_response(paginated_results) 
    
    
    
class Nombre_sdl_ct_propriosPIView1(APIView):
    pagination_class = CustomPagination
    def get(self, request, *args, **kwargs):
        # Get all provinces
        proprios = cafe_site_proprio.objects.all()
        results = []


        for proprio in proprios:
            # Récupérer les sites SDL vérifiés
            sdl_verified_sites = cafe_site.objects.filter(PROPRIETAIRE_SITE_ID=proprio, TYPE_SITE_ID=1, CONFIRM=1)
            sdl_non_verified_sites = cafe_site.objects.filter(PROPRIETAIRE_SITE_ID=proprio, TYPE_SITE_ID=1, CONFIRM=0)

            # Récupérer les sites CT vérifiés
            ct_verified_sites = cafe_site.objects.filter(PROPRIETAIRE_SITE_ID=proprio, TYPE_SITE_ID=2, CONFIRM=1)
            ct_non_verified_sites = cafe_site.objects.filter(PROPRIETAIRE_SITE_ID=proprio, TYPE_SITE_ID=2, CONFIRM=0)

            # Append results for the current proprietor
            results.append({
                'PROPRIETAIRE_SITE_ID': proprio.PROPRIETAIRE_SITE_ID,
                'PROPRIETAIRE_SITE_DESCR': proprio.PROPRIETAIRE_SITE_DESCR,  # Assuming you have a field for site description
                'sdl_verified_count': sdl_verified_sites.count(),
                'sdl_verified_details': list(sdl_verified_sites.values('RESPONSABLE', 'SITE', 'TEL_RESPONSABLE')),
                'sdl_non_verified_count': sdl_non_verified_sites.count(),
                'sdl_non_verified_details': list(sdl_non_verified_sites.values('RESPONSABLE', 'SITE', 'TEL_RESPONSABLE')),
                'ct_verified_count': ct_verified_sites.count(),
                'ct_verified_details': list(ct_verified_sites.values('RESPONSABLE', 'SITE', 'TEL_RESPONSABLE')),
                'ct_non_verified_count': ct_non_verified_sites.count(),
                'ct_non_verified_details': list(ct_non_verified_sites.values('RESPONSABLE', 'SITE', 'TEL_RESPONSABLE')),
            })

        # Pagination
        paginator = self.pagination_class()
        paginated_results = paginator.paginate_queryset(results, request)
        return paginator.get_paginated_response(paginated_results)            


class NombreCafeiculteurBySdlAPIView(APIView):
    def get(self, request, *args, **kwargs):
        # Compter le nombre de caféiculteurs par SDL (TYPE_SITE_ID = 1)
        sdl_counts = (
            cafe_site.objects.filter(TYPE_SITE_ID=1)
            .annotate(cafeiculteur_count=Count('cafe_cafeiculteur', distinct=True))
            .values('SITE_ID', 'SITE', 'cafeiculteur_count')  # Assurez-vous d'avoir un champ NOM_SITE
        )

        # Compter le nombre de caféiculteurs par CT (TYPE_SITE_ID = 2)
        ct_counts = (
            cafe_site.objects.filter(TYPE_SITE_ID=2)
            .annotate(cafeiculteur_count=Count('cafe_cafeiculteur', distinct=True))
            .values('SITE_ID', 'SITE', 'cafeiculteur_count')  # Assurez-vous d'avoir un champ NOM_SITE
        )

        return Response({
            'nombre_cafeiculteur_by_sdl': list(sdl_counts),
            'nombre_cafeiculteur_by_ct': list(ct_counts),
        }) 
 
 
    
class CafeiculteursAvecRecolteAPIView(APIView):
    def get(self, request, *args, **kwargs):
        # Agréger les quantités par CODE_CAFEICULTEUR
        total_recolte = (
            cafe_site_achat.objects
            .values('CODE_CAFEICULTEUR')
            .annotate(total_qte=Sum('QTE'))
            .filter(total_qte__gt=200)
        )

        # Récupérer les caféiculteurs correspondants
        codes_cafeiculteurs = [item['CODE_CAFEICULTEUR'] for item in total_recolte]
        cafeiculteurs = (
            cafe_cafeiculteur.objects
            .filter(CODE__in=codes_cafeiculteurs)
            .values('CAFEICULTEUR_ID', 'NOM', 'PRENOM','TELEPHONE', 'CODE')
        )
        
        # Créer une liste des résultats avec les KG
        results = []
        for cafeiculteur in cafeiculteurs:
            code = cafeiculteur['CODE']
            total_kg = total_recolte.get(CODE_CAFEICULTEUR=code)['total_qte']
            cafeiculteur['total_kg'] = total_kg
            results.append(cafeiculteur)

        return Response(results)    
    
           
class CafeSiteManagerAPIView(APIView):
    def get(self, request, *args, **kwargs):
        # Récupérer l'ID de province à partir des paramètres de requête, avec 1 comme valeur par défaut
        province_id = request.query_params.get('PROVINCE_ID', 7)

        sql = """
        SELECT 
            cafe_site."SITE_ID",
            cafe_site."PROVINCE_ID",
            cafe_site."DEVICEID" AS device_id_cafe_site,
            achat."DEVICE_ID" AS device_id_cafe_site_achat,
            cafe_site."RESPONSABLE" || ' (' || cafe_site."SITE" || ')' AS respo_affiche,
            COUNT(caf."CAFEICULTEUR_ID") AS nombre_cafeiculteurs,
            COUNT(achat."ACHAT_ID") AS nbre_achat
        FROM 
            public.cafe_site
        LEFT JOIN 
            public.cafe_cafeiculteur AS caf 
            ON caf."DEVICEID" = cafe_site."DEVICEID"
        LEFT JOIN 
            public.cafe_site_achat AS achat 
            ON achat."DEVICE_ID" = cafe_site."DEVICEID"
        WHERE 
            cafe_site."CONFIRM"=1 
            AND cafe_site."SITE" IS NOT NULL
            AND cafe_site."PROVINCE_ID" = %s  -- Filtre par province
        GROUP BY 
            cafe_site."SITE_ID",
            cafe_site."RESPONSABLE",
             achat."DEVICE_ID"
        ORDER BY 
            cafe_site."SITE" ASC;
        """

        with connection.cursor() as cursor:
            cursor.execute(sql, [province_id])  # Passer province_id comme paramètre
            cols = [col[0] for col in cursor.description]
            rows = [
                dict(zip(cols, row))
                for row in cursor.fetchall()
            ]

        return Response(rows)

# CLASS POUR LA PAGINATION
# ========================
class CustomPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'

class cafe_cafeiculteurAPIView(viewsets.ModelViewSet):
    queryset = cafe_cafeiculteur.objects.all().order_by('NOM')
    serializer_class_read=jointurecafe_cafeiculteurSerializers
    serializer_class_write = insertcafe_cafeiculteurSerializers
    filter_backends = [DjangoFilterBackend, SearchFilter]  # Ajouter le filtre DjangoFilterBackend
    filterset_fields = ["PROVINCE_ID","COMMUNE_ID","REFERENCE_ID","ZONE_ID","COLLINE_ID","SOUS_COLLINE_ID","SEXE","DEVICEID","RT","CODE","IS_DOUBLON"]  # Champs de filtrage
    search_fields = [
        "NOM",
        "PRENOM",
        "PROPRIETAIRE",
        "CNI",
        "CODE", 
        "TELEPHONE_PAIEMENT",
        'PROVINCE_ID__PROVINCE_NAME',
        'COMMUNE_ID__COMMUNE_NAME',
        'ZONE_ID__ZONE_NAME',
        'DEVICEID'
        ] 
    pagination_class=CustomPagination 
    
    # FONCTION POUR DECALER ENTRE LES SERIALIZERS
    def get_serializer_class(self):
        if self.request.method in ['GET', 'HEAD']:
            return self.serializer_class_read
        return self.serializer_class_write
    
    def paginate_queryset(self, queryset):
        if self.request.query_params.get('no_pagination', 'false').lower() == 'true':
            return None
        return super().paginate_queryset(queryset)



class Count_cafe_cafeiculteur_by_dateAPIView(APIView):
    def get(self, request, format=None):
        date_query = request.query_params.get('date', None)
        
        if date_query:
            try:
                filter_date = date.fromisoformat(date_query)
            except ValueError:
                return Response({"error": "Invalid date format, please use 'YYYY-MM-DD'"}, status=400)
        else:
            filter_date = date.today()
        data = (
            cafe_cafeiculteur.objects
            .annotate(date=TruncDate('DATE_INSERTION'))
            .filter(date=filter_date)
            .values('date')
            .annotate(count=Count('CAFEICULTEUR_ID'))
            .order_by('date')
        )

        return Response(data)

    
class Count_cafe_cafeiculteur_by_SexAPIView(APIView):
    def get(self, request):
        data = cafe_cafeiculteur.objects.aggregate(total=Count('CAFEICULTEUR_ID'),
            hommes=Count('CAFEICULTEUR_ID', filter=Q(SEXE='Homme')),
            femmes=Count('CAFEICULTEUR_ID', filter=Q(SEXE='Femme'))
        )

        return Response(data)
class Count_cafe_cafeiculteur_by_Sex_and_siteAPIView(APIView):
    def get(self, request):
        SITE_ID = request.query_params.get('SITE_ID')
        if not SITE_ID:
            return Response({"message":"SITE_ID est requis"})

        cafe_cafeiculteurs = cafe_cafeiculteur.objects.filter(REFERENCE_ID=SITE_ID)
        homme_= cafe_cafeiculteurs.filter(SEXE='Homme').count()
        femme_= cafe_cafeiculteurs.filter(SEXE='Femme').count()

        data = {
            "total_cafeiculteur_by_site": cafe_cafeiculteurs.count(),
            "hommes": homme_,
            "femmes": femme_
        }

        return Response(data)

class CountCafeiculteurByProvinceAPIView(APIView):
    def get(self, request):
        data = (
            cafe_cafeiculteur.objects
            .values('PROVINCE_ID', 'PROVINCE_ID__PROVINCE_NAME')
            .annotate(total=Count('CAFEICULTEUR_ID'))
            .order_by('PROVINCE_ID')
        )

        results = [
            {
                "province_id": item['PROVINCE_ID'],
                "province_nom": item['PROVINCE_ID__PROVINCE_NAME'],
                "nombre_cafeiculteur": item['total']
            }
            for item in data
        ]

        return Response(results)
    
    

# Récupération de l'heure locale et de la date en UTC
def get_utc_range_from_local_date(date_str, tz_str):
    """
    Convertit une date locale ("YYYY-MM-DD") en bornes UTC,
    en tenant compte du fuseau horaire sous la forme "+HH:MM" ou "-HH:MM".
    """
    sign = 1 if tz_str[0] == '+' else -1
    hours, minutes = map(int, tz_str[1:].split(":"))
    offset = timedelta(hours=hours, minutes=minutes) * sign

    local_start = datetime.datetime.strptime(date_str, "%Y-%m-%d").replace(
        hour=0, minute=0, second=0, microsecond=0, tzinfo=timezone(offset)
    )
    local_end = datetime.datetime.strptime(date_str, "%Y-%m-%d").replace(
        hour=23, minute=59, second=59, microsecond=999999, tzinfo=timezone(offset)
    )

    utc_start = local_start.astimezone(timezone.utc)
    utc_end = local_end.astimezone(timezone.utc)
    return utc_start, utc_end

# API View pour obtenir l'évolution des identifications
class GetEvolution_cafe_cafeiculteurAPIView(APIView):
    """
    Vue DRF pour obtenir l'évolution des identifications (basé sur le modèle cafe_cafeiculteur).
    
    Paramètres attendus :
      - Pour un jour unique : ?date=YYYY-MM-DD&timezone=+HH:MM
      - Pour une plage de dates : ?date_debut=YYYY-MM-DD&date_fin=YYYY-MM-DD&timezone=+HH:MM
    """

    def get(self, request, *args, **kwargs):
        tz_str = request.query_params.get("timezone", "+01:00")
        date = request.query_params.get("date")
        date_debut = request.query_params.get("date_debut")
        date_fin = request.query_params.get("date_fin")

        try:
            if date:
                # Calcul des bornes UTC pour la date donnée
                utc_start, utc_end = get_utc_range_from_local_date(date, tz_str)

                # Calcul de l'offset pour obtenir l'heure locale à partir de DATE_INSERTION (stockée en UTC)
                offset_hours, offset_minutes = map(int, tz_str[1:].split(":"))
                sign = 1 if tz_str[0] == '+' else -1
                offset = timedelta(hours=offset_hours, minutes=offset_minutes) * sign

                # Expression pour obtenir la date/heure locale
                local_datetime = ExpressionWrapper(
                    F("DATE_INSERTION") + Value(offset),
                    output_field=DateTimeField()
                )

                # Regroupement par heure locale
                qs = (
                    cafe_cafeiculteur.objects
                    .filter(DATE_INSERTION__range=(utc_start, utc_end))
                    .annotate(local_hour=ExtractHour(local_datetime))
                    .values("local_hour")
                    .annotate(count=Count("CAFEICULTEUR_ID"))
                )

                # Initialisation d'un dictionnaire avec 24 clés de "1h" à "24h"
                output = {f"{h}h": 0 for h in range(1, 25)}
                for row in qs:
                    # On ajoute 1 pour transformer l'heure (0-23) en clé de "1h" à "24h"
                    hour_key = f"{row['local_hour'] + 1}h"
                    output[hour_key] = row["count"]

                return Response(output)

            elif date_debut and date_fin:
                # Calcul des bornes pour la plage de dates
                utc_start, _ = get_utc_range_from_local_date(date_debut, tz_str)
                _, utc_end = get_utc_range_from_local_date(date_fin, tz_str)

                offset_hours, offset_minutes = map(int, tz_str[1:].split(":"))
                sign = 1 if tz_str[0] == '+' else -1
                offset = timedelta(hours=offset_hours, minutes=offset_minutes) * sign

                local_datetime = ExpressionWrapper(
                    F("DATE_INSERTION") + Value(offset),
                    output_field=DateTimeField()
                )

                qs = (
                    cafe_cafeiculteur.objects
                    .filter(DATE_INSERTION__range=(utc_start, utc_end))
                    .annotate(local_date=TruncDate(local_datetime))
                    .values("local_date")
                    .annotate(count=Count("CAFEICULTEUR_ID"))
                )

                # Construction du dictionnaire couvrant toute la plage
                start_date = datetime.datetime.strptime(date_debut, "%Y-%m-%d").date()
                end_date = datetime.datetime.strptime(date_fin, "%Y-%m-%d").date()
                delta = end_date - start_date
                output = {}
                for i in range(delta.days + 1):
                    current_date = start_date + timedelta(days=i)
                    output[current_date.isoformat()] = 0

                for row in qs:
                    output[row["local_date"].isoformat()] = row["count"]

                return Response(output)

            else:
                return Response(
                    {"error": "Paramètres de date insuffisants. Veuillez fournir soit une date, soit une plage avec date_debut et date_fin."},
                    status=status.HTTP_400_BAD_REQUEST
                )
        except Exception as error:
            return Response({"error": str(error)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET']) 
def get_cafeiculteur_period(request): 
    try:
        date_debut = request.query_params.get("date_debut")
        date_fin = request.query_params.get("date_fin")

        if not (date_debut and date_fin):
            return Response({"error": "Veuillez fournir les paramètres 'date_debut' et 'date_fin'."},status=status.HTTP_400_BAD_REQUEST)

        start_date = datetime.datetime.strptime(date_debut, "%Y-%m-%d").date()
        end_date = datetime.datetime.strptime(date_fin, "%Y-%m-%d").date()

        qs = (
            cafe_cafeiculteur.objects
            .filter(DATE_INSERTION__date__range=[start_date, end_date])
            .annotate(insertion_date=TruncDate("DATE_INSERTION"))
            .values("insertion_date")
            .annotate(count=Count("CAFEICULTEUR_ID"))
            .order_by("insertion_date")
        )

        delta = (end_date - start_date).days + 1
        date_range = [start_date + timedelta(days=i) for i in range(delta)]
  
        output = {date.isoformat(): 0 for date in date_range}
        for row in qs:
            date_str = row["insertion_date"].isoformat()
            output[date_str] = row["count"]
        return Response(output, status=status.HTTP_200_OK)

    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
class CafeiculteurPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100
    
@api_view(['GET'])
def get_cafeiculteurs_detail_by_date(request):
    try:
        date = request.query_params.get("date")
        search_term = request.query_params.get("search", "").strip()

        if not date:
            return Response({"error": "Veuillez fournir le paramètre 'date'."},status=status.HTTP_400_BAD_REQUEST)

        queryset = cafe_cafeiculteur.objects.filter(DATE_INSERTION__date=date)

        if search_term:
            queryset = queryset.filter(
                Q(NOM__icontains=search_term) | 
                Q(PRENOM__icontains=search_term)
            )
            serializer = jointurecafe_cafeiculteurSerializers(queryset, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            paginator = CafeiculteurPagination()
            paginated_queryset = paginator.paginate_queryset(queryset, request)
            serializer = jointurecafe_cafeiculteurSerializers(paginated_queryset, many=True)
            return paginator.get_paginated_response(serializer.data)
            
    except Exception as e:
        return Response({"error": f"Erreur serveur: {str(e)}"},status=status.HTTP_500_INTERNAL_SERVER_ERROR)
  
  
class AgeGroupCount(APIView):
    def get(self, request):
        query = """
            SELECT
            CASE
                WHEN EXTRACT(YEAR FROM AGE(CURRENT_DATE, "DATE_NAISSANCE")) <= 40 THEN 'Moins de 40 ans'
                WHEN EXTRACT(YEAR FROM AGE(CURRENT_DATE, "DATE_NAISSANCE")) BETWEEN 41 AND 60 THEN '41 - 60 ans'
                WHEN EXTRACT(YEAR FROM AGE(CURRENT_DATE, "DATE_NAISSANCE")) > 60 THEN '61 ans et plus'
                ELSE 'Inconnu'
            END AS tranche_age,
            COUNT(*) AS total
            FROM cafe_cafeiculteur
            WHERE "DATE_NAISSANCE" IS NOT NULL
            GROUP BY tranche_age
            ORDER BY total DESC;
        """

        with connection.cursor() as cursor:
            cursor.execute(query)
            results = cursor.fetchall()

        return Response(results, status=status.HTTP_200_OK)
    
 
class TopCafeiculteurs(APIView):
    def get(self, request):
        query = """
            SELECT DISTINCT ON (nombre_de_champs)
              cc."CAFEICULTEUR_ID",
              cc."NOM" || ' ' || cc."PRENOM" AS nom_complet,
              COUNT(cch."CAFEICULTEUR_CHAMPS_ID") AS nombre_de_champs
            FROM cafe_cafeiculteur cc
            JOIN cafe_cafeiculteur_champs cch 
              ON cc."CAFEICULTEUR_ID" = cch."CAFEICULTEUR_ID"
            GROUP BY cc."CAFEICULTEUR_ID", cc."NOM", cc."PRENOM"
            ORDER BY nombre_de_champs DESC
            LIMIT 5;
        """

        with connection.cursor() as cursor:
            cursor.execute(query)
            results = cursor.fetchall()

        return Response(results, status=status.HTTP_200_OK)
    

class CafeiculteursByRegion(APIView):
    def get(self, request):
        query = """
            SELECT 
            cr."REGION_DESCR",
            cr."REGION_ID",
            COUNT(cc."CAFEICULTEUR_ID") AS nombre_de_cafeiculteurs
        FROM cafe_cafeiculteur cc
        LEFT JOIN cafe_region cr 
            ON cc."RT" = cr."REGION_ID"  
        GROUP BY cr."REGION_DESCR", cr."REGION_ID"
        ORDER BY nombre_de_cafeiculteurs DESC;
        """

        with connection.cursor() as cursor:
            cursor.execute(query)
            results = cursor.fetchall()

        return Response(results, status=status.HTTP_200_OK)

class CafeiculteursNBPied(APIView):
    def get(self, request):
        query = """
            SELECT 
                c."CAFEICULTEUR_ID",
                c."NOM" || ' ' || c."PRENOM" AS nom_complet,
                SUM(COALESCE(ccc."NBRE_PIEDS", 0)) AS total_pieds
            FROM 
                cafe_cafeiculteur c
            JOIN 
                cafe_cafeiculteur_champs ccc 
                ON c."CAFEICULTEUR_ID" = ccc."CAFEICULTEUR_ID"
            GROUP BY 
                c."CAFEICULTEUR_ID", c."NOM", c."PRENOM"
            ORDER BY 
                total_pieds DESC
            LIMIT 5;
        """

        with connection.cursor() as cursor:
            cursor.execute(query)
            results = cursor.fetchall()

        return Response(results, status=status.HTTP_200_OK)

class CafeiculteursSansNbChamps(APIView):
    def get(self, request):
        query = """
            SELECT 
                p."PROVINCE_NAME",
                COUNT(*) AS "NB"
                FROM cafe_cafeiculteur c
                JOIN syst_provinces p ON c."PROVINCE_ID" = p."PROVINCE_ID"
                WHERE c."NBRE_CHAMPS" IS NULL
                OR c."NBRE_CHAMPS"::text = ''
                GROUP BY p."PROVINCE_NAME"
                ORDER BY p."PROVINCE_NAME";
        """

        with connection.cursor() as cursor:
            cursor.execute(query)
            results = cursor.fetchall()

        return Response(results, status=status.HTTP_200_OK)
 
 


class AchatParRegion(APIView):
    def get(self, request):
        query = """
            SELECT 
	re."REGION_ID",
    re."REGION_DESCR",
    SUM(ach."QTE_A") AS total_qte_a,
    SUM(ach."QTE_B") AS total_qte_b
FROM public.cafe_site_achat ach
 JOIN cafe_site cs ON cs."SITE_ID" = ach."SITE_ID"
LEFT JOIN cafe_region re ON re."REGION_ID" = cs."RT"
GROUP BY re."REGION_ID",re."REGION_DESCR"
ORDER BY re."REGION_DESCR";
        """

        with connection.cursor() as cursor:
            cursor.execute(query)
            results = cursor.fetchall()

        # Organiser les résultats en objets
        response_data = [
            {
                "region_id": row[0],
                "region": row[1],
                "total_qte_a": row[2],
                "total_qte_b": row[3],
            }
            for row in results
        ]

        return Response(response_data, status=status.HTTP_200_OK) 



class AchatParProvince(APIView):
    def get(self, request):
        query = """
          SELECT 
	prov."PROVINCE_ID",
    prov."PROVINCE_NAME",
    SUM(ach."QTE_A") AS total_qte_a,
    SUM(ach."QTE_B") AS total_qte_b
FROM public.cafe_site_achat ach
 JOIN cafe_site cs ON cs."SITE_ID" = ach."SITE_ID"
LEFT JOIN syst_provinces prov ON prov."PROVINCE_ID" = cs."PROVINCE_ID"
GROUP BY prov."PROVINCE_ID",prov."PROVINCE_NAME"
ORDER BY prov."PROVINCE_NAME";
        """

        with connection.cursor() as cursor:
            cursor.execute(query)
            results = cursor.fetchall()

        # Organiser les résultats en objets
        response_data = [
            {
                "province_id": row[0],
                "province": row[1],
                "total_qte_a": row[2],
                "total_qte_b": row[3],
            }
            for row in results
        ]

        return Response(response_data, status=status.HTTP_200_OK)
    
class ProprietePrivPub(APIView):
    def get(self, request):
        query = """
            SELECT 
    CASE 
        WHEN "PROPRIETAIRE_SITE_ID" = 1 THEN 'public'
        ELSE 'privé'
    END AS statut_site,
    COUNT(*) AS total
FROM public.cafe_site
WHERE "CONFIRM" = 1 AND "TYPE_SITE_ID" = 1
GROUP BY statut_site
ORDER BY statut_site;
        """

        with connection.cursor() as cursor:
            cursor.execute(query)
            results = cursor.fetchall()

        # Organiser les résultats en objets
        response_data = [
            {
                "statut_site": row[0],
                "total": row[1],
            }
            for row in results
        ]

        return Response(response_data, status=status.HTTP_200_OK)    
    
class ProprietePrivPubCt(APIView):
    def get(self, request):
        query = """
         SELECT 
    CASE 
        WHEN "PROPRIETAIRE_SITE_ID" = 1 THEN 'public'
        ELSE 'privé'
    END AS statut_site,
    COUNT(*) AS total
FROM public.cafe_site
WHERE "CONFIRM" = 1 AND "TYPE_SITE_ID" = 2
GROUP BY statut_site
ORDER BY statut_site;
        """

        with connection.cursor() as cursor:
            cursor.execute(query)
            results = cursor.fetchall()

        # Organiser les résultats en objets
        response_data = [
            {
                "statut_site": row[0],
                "total": row[1],
            }
            for row in results
        ]

        return Response(response_data, status=status.HTTP_200_OK)    


class AchatCafeculteurAPIView1(APIView):
    def get(self, request):
        rt_filter = request.query_params.get('RT')
        site_id_filter = request.query_params.get('SITE_ID')
        proprietaire_site_id_filter = request.query_params.get('PROPRIETAIRE_SITE_ID')
        province_id_filter = request.query_params.get('PROVINCE_ID')
        commune_id_filter = request.query_params.get('COMMUNE_ID')
        search_query = request.query_params.get('search', '')

        query = """
            WITH doublons AS (
                SELECT
                    "CODE",
                    "NOM",
                    "PRENOM",
                    "CNI",
                    "IS_DOUBLON",
                    "RT",
                    "PROVINCE_ID",
                    "COMMUNE_ID",
                    "REFERENCE_ID"
                FROM public.cafe_cafeiculteur
                WHERE "IS_DOUBLON" = 0
            )
            SELECT
                c."CODE",
                c."NOM",
                c."PRENOM",
                c."CNI",
                c."RT",
                cr."REGION_DESCR",
                c."PROVINCE_ID",
                pr."PROVINCE_NAME",
                c."COMMUNE_ID",
                syc."COMMUNE_NAME",
                c."REFERENCE_ID",
                csite."SITE",
                csite."PROPRIETAIRE_SITE_ID",
                csp."PROPRIETAIRE_SITE_DESCR",
                COUNT(sa.*) FILTER (WHERE sa."IS_DOUBLON" = 1) AS "DOUBLON",
                COUNT(sa.*) FILTER (WHERE sa."IS_DOUBLON" = 0) AS "NON_DOUBLON",
                COUNT(sa.*) AS "TOTAL_D_SD",
                COALESCE(SUM(sa."QTE_A") FILTER (WHERE sa."IS_DOUBLON" = 1), 0) AS "SUM_QTE_A_DOUBLON",
                COALESCE(SUM(sa."QTE_A") FILTER (WHERE sa."IS_DOUBLON" = 0), 0) AS "SUM_QTE_A_NON_DOUBLON",
                COALESCE(SUM(sa."QTE_A"), 0) AS "SUM_QTE_A_TOTAL",
                COALESCE(SUM(sa."QTE_B") FILTER (WHERE sa."IS_DOUBLON" = 1), 0) AS "SUM_QTE_B_DOUBLON",
                COALESCE(SUM(sa."QTE_B") FILTER (WHERE sa."IS_DOUBLON" = 0), 0) AS "SUM_QTE_B_NON_DOUBLON",
                COALESCE(SUM(sa."QTE_B"), 0) AS "SUM_QTE_B_TOTAL"
            FROM doublons c
            LEFT JOIN public.cafe_site_achat sa ON sa."CODE_CAFEICULTEUR" = c."CODE"
            LEFT JOIN public.syst_provinces pr ON pr."PROVINCE_ID" = c."PROVINCE_ID"
            LEFT JOIN cafe_region cr ON cr."REGION_ID" = c."RT"
            LEFT JOIN syst_communes syc ON syc."COMMUNE_ID" = c."COMMUNE_ID"
            LEFT JOIN cafe_site csite ON csite."SITE_ID" = c."REFERENCE_ID"
            LEFT JOIN cafe_site_proprio csp ON csp."PROPRIETAIRE_SITE_ID" = csite."PROPRIETAIRE_SITE_ID"
            WHERE 1=1
        """

        # Ajouter des filtres
        if rt_filter:
            query += ' AND c."RT" = %s'
        if site_id_filter:
            query += ' AND csite."SITE_ID" = %s'
        if proprietaire_site_id_filter:
            query += ' AND csite."PROPRIETAIRE_SITE_ID" = %s'
        if province_id_filter:
            query += ' AND c."PROVINCE_ID" = %s'
        if commune_id_filter:
            query += ' AND c."COMMUNE_ID" = %s'
        if search_query:
            query += ' AND (c."NOM" ILIKE %s OR c."PRENOM" ILIKE %s)'

        query += """
            GROUP BY
                c."CODE", c."NOM", c."PRENOM", c."CNI", c."IS_DOUBLON", c."RT",
                cr."REGION_DESCR", c."PROVINCE_ID", pr."PROVINCE_NAME", c."COMMUNE_ID",
                syc."COMMUNE_NAME", c."REFERENCE_ID", csite."SITE", csite."PROPRIETAIRE_SITE_ID", 
                csp."PROPRIETAIRE_SITE_DESCR"
            ORDER BY
                c."NOM", c."PRENOM";
        """

        params = []
        if rt_filter:
            params.append(rt_filter)
        if site_id_filter:
            params.append(site_id_filter)
        if proprietaire_site_id_filter:
            params.append(proprietaire_site_id_filter)
        if province_id_filter:
            params.append(province_id_filter)
        if commune_id_filter:
            params.append(commune_id_filter)
        if search_query:
            params.extend([f'%{search_query}%', f'%{search_query}%'])

        with connection.cursor() as cursor:
            cursor.execute(query, params)
            rows = cursor.fetchall()

        # Conversion des résultats en liste de dictionnaires
        results = [
            {
                "CODE": row[0],
                "NOM": row[1],
                "PRENOM": row[2],
                "CNI": row[3],
                "RT": row[4],
                "REGION_DESCR": row[5],
                "PROVINCE_ID": row[6],
                "PROVINCE_NAME": row[7],
                "COMMUNE_ID": row[8],
                "COMMUNE_NAME": row[9],
                "REFERENCE_ID": row[10],
                "SITE": row[11],
                "PROPRIETAIRE_SITE_ID": row[12],
                "PROPRIETAIRE_SITE_DESCR": row[13],
                "DOUBLON": row[14],
                "NON_DOUBLON": row[15],
                "TOTAL_D_SD": row[16],
                "SUM_QTE_A_DOUBLON": row[17],
                "SUM_QTE_A_NON_DOUBLON": row[18],
                "SUM_QTE_A_TOTAL": row[19],
                "SUM_QTE_B_DOUBLON": row[20],
                "SUM_QTE_B_NON_DOUBLON": row[21],
                "SUM_QTE_B_TOTAL": row[22],
            }
            for row in rows
        ]

        # Pagination
        paginator = CustomPagination()
        paginated_results = paginator.paginate_queryset(results, request)

        return paginator.get_paginated_response(paginated_results)

    
class AchatCafeculteurAPIView(APIView):
    def get(self, request):
        query = """
            SELECT
                c."CODE",
                c."NOM",
                c."PRENOM",
                c."CNI",
                c."RT",
                c."PROVINCE_ID",
                c."COMMUNE_ID",
                c."REFERENCE_ID",
                COUNT(sa."ACHAT_ID") FILTER (WHERE sa."IS_DOUBLON" = 1) AS "DOUBLON",
                COUNT(sa."ACHAT_ID") FILTER (WHERE sa."IS_DOUBLON" = 0) AS "NON_DOUBLON",
                COUNT(sa."ACHAT_ID") AS "TOTAL_D_SD",
                COALESCE(SUM(sa."QTE_A") FILTER (WHERE sa."IS_DOUBLON" = 1), 0) AS "SUM_QTE_A_DOUBLON",
                COALESCE(SUM(sa."QTE_A") FILTER (WHERE sa."IS_DOUBLON" = 0), 0) AS "SUM_QTE_A_NON_DOUBLON",
                COALESCE(SUM(sa."QTE_A"), 0) AS "SUM_QTE_A_TOTAL",
                COALESCE(SUM(sa."QTE_B") FILTER (WHERE sa."IS_DOUBLON" = 1), 0) AS "SUM_QTE_B_DOUBLON",
                COALESCE(SUM(sa."QTE_B") FILTER (WHERE sa."IS_DOUBLON" = 0), 0) AS "SUM_QTE_B_NON_DOUBLON",
                COALESCE(SUM(sa."QTE_B"), 0) AS "SUM_QTE_B_TOTAL"
            FROM public.cafe_cafeiculteur c
            LEFT JOIN public.cafe_site_achat sa ON sa."CODE_CAFEICULTEUR" = c."CODE"
            GROUP BY
                c."CODE",
                c."NOM",
                c."PRENOM",
                c."CNI",
                c."RT",
                c."PROVINCE_ID",
                c."COMMUNE_ID",
                c."REFERENCE_ID"
            ORDER BY
                c."NOM",
                c."PRENOM";
        """

        with connection.cursor() as cursor:
            cursor.execute(query)
            results = cursor.fetchall()

        # Pagination
        paginator = CustomPagination()
        paginated_results = paginator.paginate_queryset(results, request)

        return paginator.get_paginated_response(paginated_results) 
    
class DashboardAnomalieView(APIView):
    pagination_class = CustomPagination  # Ajout de la pagination

    def get(self, request):
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT sa."CODE_CAFEICULTEUR",sa."NOM_CAFEICULTEUR",sa."NUMERO_RECU",sa."NUMERO_FICHE",sa."PAGE",sa."QTE_A",sa."QTE_B",cs."SITE",sp."PROVINCE_NAME",cs."RESPONSABLE",cs."TEL_RESPONSABLE"
                    FROM public.cafe_site_achat sa
                    LEFT JOIN public.cafe_cafeiculteur cc ON sa."CODE_CAFEICULTEUR" = cc."CODE"
                    LEFT JOIN cafe_site cs ON cs."SITE_ID" = sa."SITE_ID"
                    LEFT JOIN syst_provinces sp ON sp."PROVINCE_ID" = cs."PROVINCE_ID"
                    WHERE cc."CODE" IS NULL AND cs."CONFIRM" = 0;
                """)
                
                columns = [col[0] for col in cursor.description]
                results = [dict(zip(columns, row)) for row in cursor.fetchall()]

            paginator = self.pagination_class()
            paginated_results = paginator.paginate_queryset(results, request)
            
            return paginator.get_paginated_response({
                'count': len(results),  # Total sans pagination
                'results': paginated_results
            })

        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)    
