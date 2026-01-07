from .models import cafe_site_achat
from cafe_app.modules.cafe_cafeiculteur.models import cafe_cafeiculteur
from .serialisers import jointurecafe_site_achatSerializers,insertcafe_site_achatSerializers,insertcafe_site_achatSerializers2
from rest_framework import viewsets
from rest_framework.views import APIView
from cafe_app.modules.cafe_site_achat.models import cafe_site_achat
from rest_framework.response import Response
from django.db.models import Count, Sum, Q
from rest_framework import status
from rest_framework.decorators import api_view
from datetime import datetime
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.pagination import PageNumberPagination
from rest_framework.filters import SearchFilter
from django.db.models import Count
from django.db.models.functions import TruncDate, TruncHour
from rest_framework.exceptions import ValidationError
from django.db import connection

class CustomPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
 
class cafe_site_achat_ca_sup_cbView(APIView):
    pagination_class = CustomPagination

    def get(self, request):
        proprietaire_site_id = request.query_params.get('PROPRIETAIRE_SITE_ID')
        search = request.query_params.get('search')

        base_query = """
            SELECT  
              csa."SITE_ID", 
              cs."SITE",
              cst."TYPE_SITE_DESCR",
              csp."PROPRIETAIRE_SITE_DESCR",
              SUM("QTE_A") AS "CA", 
              SUM("QTE_B") AS "CB"
            FROM 
              public.cafe_site_achat csa
            LEFT JOIN cafe_site cs ON cs."SITE_ID" = csa."SITE_ID"
            LEFT JOIN cafe_site_type cst ON cst."TYPE_SITE_ID" = cs."TYPE_SITE_ID"
            LEFT JOIN cafe_site_proprio csp ON csp."PROPRIETAIRE_SITE_ID" = cs."PROPRIETAIRE_SITE_ID"
            WHERE 
              cs."TYPE_SITE_ID" IN (1, 2)
        """

        params = []

        if proprietaire_site_id:
            base_query += ' AND cs."PROPRIETAIRE_SITE_ID" = %s'
            params.append(proprietaire_site_id)

        if search:
            base_query += """
              AND (
                  cs."SITE" ILIKE %s OR
                  csp."PROPRIETAIRE_SITE_DESCR" ILIKE %s
              )
            """
            like_search = f"%{search}%"
            params.extend([like_search, like_search])

        base_query += """
            GROUP BY 
              csa."SITE_ID", cs."SITE", cst."TYPE_SITE_DESCR", csp."PROPRIETAIRE_SITE_DESCR"
            HAVING 
              SUM("QTE_A") > SUM("QTE_B")
        """

        try:
            with connection.cursor() as cursor:
                cursor.execute(base_query, params)
                columns = [col[0] for col in cursor.description]
                results = [dict(zip(columns, row)) for row in cursor.fetchall()]

            paginator = self.pagination_class()
            page = paginator.paginate_queryset(results, request)
            return paginator.get_paginated_response(page)

        except Exception as e:
            return Response(
                {"error": f"Erreur lors de la requête : {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
class cafe_site_achat_cb_sup_caView(APIView):
    pagination_class = CustomPagination

    def get(self, request):
        proprietaire_site_id = request.query_params.get('PROPRIETAIRE_SITE_ID')
        search = request.query_params.get('search')

        base_query = """
            SELECT  
              csa."SITE_ID", 
              cs."SITE",
              cst."TYPE_SITE_DESCR",
              csp."PROPRIETAIRE_SITE_DESCR",
              SUM("QTE_A") AS "CA", 
              SUM("QTE_B") AS "CB"
            FROM 
              public.cafe_site_achat csa
            LEFT JOIN cafe_site cs ON cs."SITE_ID" = csa."SITE_ID"
            LEFT JOIN cafe_site_type cst ON cst."TYPE_SITE_ID" = cs."TYPE_SITE_ID"
            LEFT JOIN cafe_site_proprio csp ON csp."PROPRIETAIRE_SITE_ID" = cs."PROPRIETAIRE_SITE_ID"
            WHERE 
              cs."TYPE_SITE_ID" IN (1, 2)
        """

        params = []

        if proprietaire_site_id:
            base_query += ' AND cs."PROPRIETAIRE_SITE_ID" = %s'
            params.append(proprietaire_site_id)

        if search:
            base_query += """
              AND (
                  cs."SITE" ILIKE %s OR
                  csp."PROPRIETAIRE_SITE_DESCR" ILIKE %s
              )
            """
            like_search = f"%{search}%"
            params.extend([like_search, like_search])

        base_query += """
            GROUP BY 
              csa."SITE_ID", cs."SITE", cst."TYPE_SITE_DESCR", csp."PROPRIETAIRE_SITE_DESCR"
            HAVING 
              SUM("QTE_A") < SUM("QTE_B")
        """

        try:
            with connection.cursor() as cursor:
                cursor.execute(base_query, params)
                columns = [col[0] for col in cursor.description]
                results = [dict(zip(columns, row)) for row in cursor.fetchall()]

            paginator = self.pagination_class()
            page = paginator.paginate_queryset(results, request)
            return paginator.get_paginated_response(page)

        except Exception as e:
            return Response(
                {"error": f"Erreur lors de la requête : {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

  
class detail_achat_par_site_cb_sup_caView(APIView):
    pagination_class = CustomPagination

    def get(self, request):
        site_id = request.query_params.get("SITE_ID")
        date_debut = request.query_params.get("DATE_DEBUT")
        date_fin = request.query_params.get("DATE_FIN")

        if not site_id:
            return Response({"error": "SITE_ID est requis"}, status=status.HTTP_400_BAD_REQUEST)

        query = """
        SELECT 
            ca."ACHAT_ID",
            ca."QTE_A",
            ca."QTE_B",
            ca."DATE_INSERTION",
            ca."NOM_CAFEICULTEUR",
            ca."NUMERO_FICHE",
            ca."NUMERO_RECU",
            ca."PAGE"
        FROM cafe_site_achat ca
        WHERE ca."SITE_ID" = %s
          AND ca."QTE_A" < ca."QTE_B"
        """
        params = [site_id]

        if date_debut and date_fin:
            query += ' AND ca."DATE_INSERTION"::date BETWEEN %s AND %s'
            params.extend([date_debut, date_fin])
        elif date_debut:
            query += ' AND ca."DATE_INSERTION"::date = %s'
            params.append(date_debut)

        try:
            with connection.cursor() as cursor:
                cursor.execute(query, params)
                columns = [col[0] for col in cursor.description]
                rows = cursor.fetchall()
                data = [dict(zip(columns, row)) for row in rows]

            paginator = self.pagination_class()
            page = paginator.paginate_queryset(data, request, view=self)
            return paginator.get_paginated_response(page)

        except Exception as e:
            return Response(
                {"error": f"Erreur d'exécution : {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class detail_achat_par_site_ca_sup_cbView(APIView):
    pagination_class = CustomPagination

    def get(self, request):
        site_id = request.query_params.get("SITE_ID")
        date_debut = request.query_params.get("DATE_DEBUT")
        date_fin = request.query_params.get("DATE_FIN")

        if not site_id:
            return Response({"error": "SITE_ID est requis"}, status=status.HTTP_400_BAD_REQUEST)

        query = """
        SELECT 
            ca."ACHAT_ID",
            ca."QTE_A",
            ca."QTE_B",
            ca."DATE_INSERTION",
            ca."NOM_CAFEICULTEUR",
            ca."NUMERO_FICHE",
            ca."NUMERO_RECU",
            ca."PAGE"
        FROM cafe_site_achat ca
        WHERE ca."SITE_ID" = %s
          AND ca."QTE_A" > ca."QTE_B"
        """
        params = [site_id]

        if date_debut and date_fin:
            query += ' AND ca."DATE_INSERTION"::date BETWEEN %s AND %s'
            params.extend([date_debut, date_fin])
        elif date_debut:
            query += ' AND ca."DATE_INSERTION"::date = %s'
            params.append(date_debut)

        try:
            with connection.cursor() as cursor:
                cursor.execute(query, params)
                columns = [col[0] for col in cursor.description]
                rows = cursor.fetchall()
                data = [dict(zip(columns, row)) for row in rows]

            paginator = self.pagination_class()
            page = paginator.paginate_queryset(data, request)
            return paginator.get_paginated_response(page)

        except Exception as e:
            return Response(
                {"error": f"Erreur d'exécution : {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
class DateValidationMixin:
    """
       NOTICE: Cette classe est utilise pour valider DEUX dates
            au format : annee - mois -jour :  2025-05-20
        
       USAGE: A utiliser dans le ModelViewSet
       
       EXEMPLE : Apres importation ,on herite sur le ModelViewSet
       class cafe_site_achatAPIView(DateValidationMixin,viewsets.ModelViewSet):


    """
    def validate_dates(self, date_start, date_end):
        try:
            if date_start:
                datetime.strptime(date_start, '%Y-%m-%d')
            if date_end:
                datetime.strptime(date_end, '%Y-%m-%d')
        except ValueError:
            raise ValidationError("Format de date invalide. Utilisez YYYY-MM-DD")


    
class cafe_site_achatAPIView(DateValidationMixin,viewsets.ModelViewSet):
    queryset = cafe_site_achat.objects.all().order_by('-ACHAT_ID')
    serializer_class_read=jointurecafe_site_achatSerializers
    serializer_class_write = insertcafe_site_achatSerializers2
    filter_backends = [DjangoFilterBackend,SearchFilter]
    filterset_fields = ["CODE_CAFEICULTEUR","DEVICE_ID","PROVINCE_ID","COMMUNE_ID","TYPE_SITE_ID","ZONE_ID","COLLINE_ID","PROPRIETAIRE_SITE_ID","SITE_ID","RT","IS_DOUBLON"]
    search_fields = ['CODE_CAFEICULTEUR','DEVICE_ID','DATE_ACHAT','NOM_CAFEICULTEUR','NUMERO_FICHE','NUMERO_RECU','PAGE','SITE_ID__EMAIL_RESPONSABLE','SITE_ID__RESPONSABLE','SITE_ID__CNI','SITE_ID__PREVISION','SITE_ID__TEL_RESPONSABLE','SITE_ID__SECTEUR','SITE_ID__DEVICEID','SITE_ID__PROVINCE_ID__PROVINCE_NAME','SITE_ID__COMMUNE_ID__COMMUNE_NAME','SITE_ID__ZONE_ID__ZONE_NAME','PROVINCE_ID__PROVINCE_NAME','COMMUNE_ID__COMMUNE_NAME','ZONE_ID__ZONE_NAME']
    pagination_class=CustomPagination
    
    def get_queryset(self):
        queryset = super().get_queryset()
        date_start = self.request.query_params.get('date_start')
        date_end = self.request.query_params.get('date_end')
        self.validate_dates(date_start, date_end)
        if date_start and date_end:
            queryset = queryset.filter(DATE_ACHAT__range=[date_start, date_end])  
        return queryset
   
    # FONCTION POUR DECALER ENTRE LES SERIALIZERS
    def get_serializer_class(self):
        if self.request.method in ['GET', 'HEAD']:
            return self.serializer_class_read
        return self.serializer_class_write
    
    def paginate_queryset(self, queryset):
        if self.request.query_params.get('no_pagination', 'false').lower() == 'true':
            return None
        return super().paginate_queryset(queryset)
    
class CafeiculteurVendeursCountView(APIView):
    def get(self, request, *args, **kwargs):
        count = cafe_site_achat.objects.values('CODE_CAFEICULTEUR').distinct().count()
        return Response({
            "nombre_cafeiculteurs": count,
            "message": "Nombre de caféiculteurs ayant vendu du café"
        })

class cafe_cafeiculteur_by_codeAPIView(APIView):
    def get(self, request, format=None):
        # Compter le nombre distinct de CODE_CAFEICULTEUR
        nb_cafeiculteur = cafe_site_achat.objects.values('CODE_CAFEICULTEUR').distinct().count()
        
        # Compter le nombre distinct de SITE_ID avec TYPE_SITE_ID=1
        nb_sdl = cafe_site_achat.objects.filter(SITE_ID__TYPE_SITE_ID=1).values('SITE_ID').distinct().count()
        
        # Agrégation des quantités A et B
        total_quantities = cafe_site_achat.objects.aggregate(
            somme_qte_a=Sum('QTE_A'),  # Somme des quantités A
            somme_qte_b=Sum('QTE_B')   # Somme des quantités B
        )
        
        # Récupérer les sommes avec une gestion de valeur None
        somme_qte_a = total_quantities['somme_qte_a'] or 0
        somme_qte_b = total_quantities['somme_qte_b'] or 0
        
        return Response({
            "nombre_cafeiculteur": nb_cafeiculteur,
            "nombre_sdl": nb_sdl,
            "somme_cerise_A": somme_qte_a,
            "somme_cerise_B": somme_qte_b,
            "somme_cerise_A_B": somme_qte_a + somme_qte_b,
        }, status=status.HTTP_200_OK)
        

@api_view(['GET'])
def cafe_site_achat_distinct_site_id(request):

    qs = (
        cafe_site_achat.objects.prefetch_related("SITE_ID")
        .order_by("SITE_ID", "-DATE_INSERTION")
        .distinct("SITE_ID")
    )
    
    paginator = CustomPagination()
    page = paginator.paginate_queryset(qs, request)

    serializer = insertcafe_site_achatSerializers(page, many=True)
    return paginator.get_paginated_response(serializer.data)


@api_view(['GET'])
def cafe_site_achat_distinct_code_cafeiculteur(request):
    qs = (
        cafe_site_achat.objects
        .order_by('CODE_CAFEICULTEUR', '-DATE_INSERTION')
        .distinct('CODE_CAFEICULTEUR')
    )
    
    paginator = CustomPagination()
    page = paginator.paginate_queryset(qs, request)
    serializer = insertcafe_site_achatSerializers(page, many=True)
    return paginator.get_paginated_response(serializer.data)


def validate_dates(date_start, date_end):
    try:
        if date_start:
            datetime.strptime(date_start, '%Y-%m-%d')
        if date_end:
            datetime.strptime(date_end, '%Y-%m-%d')
    except ValueError:
        raise ValidationError("Format de date invalide. Utilisez YYYY-MM-DD")
    
class cafe_site_achat_superieur_200_par_codeView(APIView):
    pagination_class = CustomPagination
    def get(self, request):
        # Calcul des sommes par CODE_CAFEICULTEUR distinct avec QTE_A + QTE_B > 200
        cafeiculteur_totals = cafe_site_achat.objects.values('CODE_CAFEICULTEUR').annotate(
            sum_QTE_A=Sum('QTE_A'),
            sum_QTE_B=Sum('QTE_B')
        ).filter(sum_QTE_A__gt=0, sum_QTE_B__gt=0).annotate(
            total_QTE=Sum('QTE_A') + Sum('QTE_B')
        ).filter(total_QTE__gt=200).order_by('CODE_CAFEICULTEUR')

        # Formatage des résultats
        results = [
            {
                'CODE_CAFEICULTEUR': item['CODE_CAFEICULTEUR'],
                'sum_QTE_A': item['sum_QTE_A'] or 0,
                'sum_QTE_B': item['sum_QTE_B'] or 0,
                'total_QTE': item['total_QTE'] or 0
            }
            for item in cafeiculteur_totals
        ]

        # Application de la pagination
        paginator = self.pagination_class()
        paginated_results = paginator.paginate_queryset(results, request)
        return paginator.get_paginated_response(paginated_results)
    

class CafeSiteAchatTotalsView(APIView):
    def get(self, request):
        totals = cafe_site_achat.objects.aggregate(
            total_QTE_A=Sum('QTE_A'),
            total_QTE_B=Sum('QTE_B'),
            total_count=Count('ACHAT_ID')
        )
        return Response({'CERISE_QTE_A': totals['total_QTE_A'] or 0,'CERISE_QTE_B': totals['total_QTE_B'] or 0,'TOTAL_ACHAT': totals['total_count']}, status=status.HTTP_200_OK)

@api_view(['GET'])
def filter_cafe_site_achat_by_site_id(request):
    try:
        
        site_id = request.query_params.get('SITE_ID')
        date_start = request.query_params.get('date_start')
        date_end = request.query_params.get('date_end')
        if not site_id:
            return Response({"error": "SITE_ID is required"}, status=status.HTTP_400_BAD_REQUEST)
        
        filtered_data = cafe_site_achat.objects.filter(SITE_ID=site_id)
        if date_start and date_end:
            try:
                date_start_dt = datetime.strptime(date_start, '%Y-%m-%d')
                date_end_dt = datetime.strptime(date_end, '%Y-%m-%d')
                filtered_data = filtered_data.filter(DATE_ACHAT__range=[date_start_dt, date_end_dt])
            except ValueError:
                return Response({"error": "Format de date invalide. Utilisez YYYY-MM-DD"}, status=status.HTTP_400_BAD_REQUEST)
            
        total_cafeiculteur=cafe_cafeiculteur.objects.filter(REFERENCE_ID=site_id).count()

        aggregated_data = filtered_data.aggregate(
            
            total_ca=Sum('QTE_A'),
            total_cb=Sum('QTE_B'),
            total_cab=Sum('QTE')
        )

        # Handle None values in the aggregation
        total_ca = aggregated_data['total_ca'] or 0
        total_cb = aggregated_data['total_cb'] or 0
        total_cab = aggregated_data['total_cab'] or 0

        # Return the response
        return Response({
            "SITE_ID": site_id,
            "total_ca": total_ca,
            "total_cb": total_cb,
            "total_cab": total_cab,
            "total_cafeiculteur": total_cafeiculteur,
            
        }, status=status.HTTP_200_OK)

    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(["GET"])
def cafe_site_achat_by_day(request):
    try:
        today = request.query_params.get("BY_DATE")
        if not today:
            return Response(
                {"error": "BY_DATE is required"}, status=status.HTTP_400_BAD_REQUEST
            )
            
        # Agrégation des quantités A et B
        total_quantities = cafe_site_achat.objects.filter(
            DATE_INSERTION__date=today
        ).aggregate(
            somme_qte_a=Sum("QTE_A"),  # Somme des quantités A
            somme_qte_b=Sum("QTE_B"),  # Somme des quantités B
        )

        # Récupérer les sommes avec une gestion de valeur None
        somme_qte_a = total_quantities["somme_qte_a"] or 0
        somme_qte_b = total_quantities["somme_qte_b"] or 0

        return Response(
            {
                "somme_cerise_A": somme_qte_a,
                "somme_cerise_B": somme_qte_b,
                "somme_cerise_A_B": somme_qte_a + somme_qte_b,
            },
            status=status.HTTP_200_OK,
        )

    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(["GET"])
def cafe_site_achat_journalier(request):
    try:
        today = request.query_params.get("BY_DATE")

        if not today:
            return Response(
                {"error": "BY_DATE is required"}, status=status.HTTP_400_BAD_REQUEST
            )

        qs = (
            cafe_site_achat.objects.filter(DATE_INSERTION__date=today)
            .annotate(hour=TruncHour("DATE_INSERTION"))
            .values("hour")
            .annotate(
                total=Count("ACHAT_ID"),
            )
            .order_by("hour")
        )

        type_site_1 = qs.filter(TYPE_SITE_ID=1)
        type_site_2 = qs.filter(TYPE_SITE_ID=2)

        return Response(
            {"data": {"typeSite1": type_site_1, "typeSite2": type_site_2}},
            status=status.HTTP_200_OK,
        )

    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(["GET"])
def cafe_site_achat_by_date_interval(request):
    try:
        start = request.query_params.get("from")
        end = request.query_params.get("to")

        # Agrégation des quantités A et B
        qs = cafe_site_achat.objects

        if start:
            qs = qs.filter(DATE_INSERTION__date__gte=start)

        if end:
            qs = qs.filter(DATE_INSERTION__date__lte=end)

        total_quantities = qs.aggregate(
            somme_qte_a=Sum("QTE_A"),  # Somme des quantités A
            somme_qte_b=Sum("QTE_B"),  # Somme des quantités B
        )
        # Récupérer les sommes avec une gestion de valeur None
        somme_qte_a = total_quantities["somme_qte_a"] or 0
        somme_qte_b = total_quantities["somme_qte_b"] or 0

        return Response(
            {
                "somme_cerise_A": somme_qte_a,
                "somme_cerise_B": somme_qte_b,
                "somme_cerise_A_B": somme_qte_a + somme_qte_b,
            },
            status=status.HTTP_200_OK,
        )

    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(["GET"])
def cafe_site_achat_global(request):
    try:
        start = request.query_params.get("from")
        end = request.query_params.get("to")

        qs = (
            cafe_site_achat.objects.annotate(date=TruncDate("DATE_INSERTION"))
            .values("date")
            .annotate(
                total=Count("ACHAT_ID"),
            )
            .order_by("date")
        )

        if start:
            qs = qs.filter(DATE_INSERTION__date__gte=start)

        if end:
            qs = qs.filter(DATE_INSERTION__date__lte=end)

        return Response({"data": qs}, status=status.HTTP_200_OK)

    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(["GET"])
def cafe_site_achat_journalier_detail(request):
    try:
        today = request.query_params.get("BY_DATE")
        type_site = request.query_params.get("TYPE_SITE_ID")

        if not today:
            return Response(
                {"error": "BY_DATE is required"}, status=status.HTTP_400_BAD_REQUEST
            )

        qs = (
            cafe_site_achat.objects.annotate(hour=TruncHour("DATE_INSERTION"))
            .filter(hour=today)
            .order_by("-DATE_INSERTION")
        )

        if type_site:
            qs.filter(TYPE_SITE_ID=type_site)

        paginator = CustomPagination()
        page = paginator.paginate_queryset(qs, request)

        serializer = insertcafe_site_achatSerializers(page, many=True)
        return paginator.get_paginated_response(serializer.data)

    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(["GET"])
def cafe_site_achat_global_detail(request):
    try:
        date = request.query_params.get("by_date")

        if not date:
            return Response(
                {"error": "`by_date` query parameter is required"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        qs = (
            cafe_site_achat.objects.annotate(by_date=TruncDate("DATE_INSERTION"))
            .filter(by_date=date)
            .order_by("-DATE_INSERTION")
        )

        paginator = CustomPagination()
        page = paginator.paginate_queryset(qs, request)

        serializer = insertcafe_site_achatSerializers(page, many=True)
        return paginator.get_paginated_response(serializer.data)

    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)