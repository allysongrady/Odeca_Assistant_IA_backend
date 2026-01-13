
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db import connection
from rest_framework.decorators import api_view
from cafe_app.modules.cafe_site_achat.models import cafe_site_achat
from cafe_app.modules.cafe_site_achat.serialisers import insertcafe_site_achatSerializers
from rest_framework.pagination import PageNumberPagination


# @api_view(['GET'])
# def cafe_site_achat_distinct_site_id(request):

#     qs = (
#         cafe_site_achat.objects.prefetch_related("SITE_ID")
#         .order_by("SITE_ID", "-DATE_INSERTION")
#         .distinct("SITE_ID")
#     )
    
#     paginator = PageNumberPagination()
#     page = paginator.paginate_queryset(qs, request)

#     serializer = insertcafe_site_achatSerializers(page, many=True)
#     return paginator.get_paginated_response(serializer.data)

# class CafeiculteurDuplicatesWithBirthDateView(APIView):
#     pagination_class = PageNumberPagination
#     def get(self, request):
#         try:
#             with connection.cursor() as cursor:
#                 cursor.execute("""
#                     SELECT 
#                         "NOM", 
#                         "PRENOM", 
#                         "CNI", 
#                         COUNT(*) as "NB_FOIS"
#                     FROM cafe_cafeiculteur
#                     GROUP BY "NOM", "PRENOM", "CNI"
#                     HAVING COUNT(*) > 1
#                     ORDER BY "NB_FOIS" DESC
#                 """)
#                 columns = [col[0] for col in cursor.description]
#                 results = [
#                     dict(zip(columns, row))
#                     for row in cursor.fetchall()
#                 ]
            
#             paginator = self.pagination_class()
#             paginated_results = paginator.paginate_queryset(results, request)
#             return paginator.get_paginated_response({'count': len(results),'results': paginated_results})
            
#         except Exception as e:
#             return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# Taux normal CT
class TauxNormalCTView(APIView):
    pagination_class = PageNumberPagination
    def get(self, request):
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT DISTINCT ON (
                        unaccent(UPPER(TRIM(nom_prenom))),
                        unaccent(UPPER(TRIM(code_cafeiculteur)))
                    )

                        nom_prenom AS "NOM PRENOM RH",
                        CONCAT("NOM", ' ',"PRENOM") AS "NOM PRENOM IDENT",
                        code_cafeiculteur AS "CODE RH",
                        "CODE" AS "CODE IDENT",
                        cni AS "CNI",
                        province AS "PROVINCE",
                        commune AS "COMMUNE",
                        colline AS "COLLINE",
                        type_sdl_ct AS "TYPE",
                        sdl_ct AS "SITE",
                      societe AS "SOCIETE",
                        quantite_ca AS "QTE CA",
                        quantite_cb AS "QTE CB",
                        ((quantite_ca * 2800) + (quantite_cb * 1400)) AS "MONTANT_TOTAL",

                        /* 🔹 Taux sécurisé */
                        ((quantite_cb * 100) / NULLIF(quantite_ca, 0)) AS "TAUX",

                        /* 🔹 Nombre de champs */
                        (
                            SELECT COUNT(*)
                            FROM public.cafe_cafeiculteur_champs ch
                            WHERE ch."CAFEICULTEUR_ID" = cafe_cafeiculteur."CAFEICULTEUR_ID"
                        ) AS "NB_CHAMPS",

                        /* 🔹 Nombre total de pieds */
                        COALESCE(
                            (
                                SELECT SUM("NBRE_PIEDS")
                                FROM public.cafe_cafeiculteur_champs ch
                                WHERE ch."CAFEICULTEUR_ID" = cafe_cafeiculteur."CAFEICULTEUR_ID"
                            ),
                            cafe_cafeiculteur."NBRE_PIEDS"
                        ) AS "NBRE_PIEDS"

                    FROM public.cafeiculteurs_rapport_h_v2
                    LEFT JOIN cafe_cafeiculteur
                        ON unaccent(UPPER(TRIM(cafe_cafeiculteur."CODE")))
                        = unaccent(UPPER(TRIM(cafeiculteurs_rapport_h_v2.code_cafeiculteur)))

                    WHERE
                        ((quantite_ca * 2800) + (quantite_cb * 1400)) > 3000000
                    AND ((quantite_cb * 100) / NULLIF(quantite_ca, 0)) >= 15
                    AND type_sdl_ct LIKE 'CT'

                    ORDER BY
                        unaccent(UPPER(TRIM(nom_prenom))),
                        unaccent(UPPER(TRIM(code_cafeiculteur))),
                        ((quantite_ca * 2800) + (quantite_cb * 1400)) DESC;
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

# Taux anormal SDL
class TauxAnormalSDLView(APIView):
    pagination_class = PageNumberPagination
    def get(self, request):
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                        SELECT DISTINCT ON (
                            unaccent(UPPER(TRIM(nom_prenom))),
                            unaccent(UPPER(TRIM(code_cafeiculteur)))
                        )

                            nom_prenom AS "NOM PRENOM RH",
                            CONCAT("NOM", ' ',"PRENOM") AS "NOM PRENOM IDENT",
                            code_cafeiculteur AS "CODE RH",
                            "CODE" AS "CODE IDENT",
                            cni AS "CNI",
                            province AS "PROVINCE",
                            commune AS "COMMUNE",
                            colline AS "COLLINE",
                            type_sdl_ct AS "TYPE",
                            sdl_ct AS "SITE",
                          societe AS "SOCIETE",
                            quantite_ca AS "QTE CA",
                            quantite_cb AS "QTE CB",
                            ((quantite_ca * 2800) + (quantite_cb * 1400)) AS "MONTANT_TOTAL",

                            /* 🔹 Taux sécurisé */
                            ((quantite_cb * 100) / NULLIF(quantite_ca, 0)) AS "TAUX",
                          ((15-((quantite_cb * 100) / NULLIF(quantite_ca, 0)))* ((quantite_ca + quantite_cb) * 1400)) AS "MANQUE_A_GAGNER", 

                            /* 🔹 Nombre de champs */
                            (
                                SELECT COUNT(*)
                                FROM public.cafe_cafeiculteur_champs ch
                                WHERE ch."CAFEICULTEUR_ID" = cafe_cafeiculteur."CAFEICULTEUR_ID"
                            ) AS "NB_CHAMPS",

                            /* 🔹 Nombre total de pieds */
                            COALESCE(
                                (
                                    SELECT SUM("NBRE_PIEDS")
                                    FROM public.cafe_cafeiculteur_champs ch
                                    WHERE ch."CAFEICULTEUR_ID" = cafe_cafeiculteur."CAFEICULTEUR_ID"
                                ),
                                cafe_cafeiculteur."NBRE_PIEDS"
                            ) AS "NBRE_PIEDS"

                        FROM public.cafeiculteurs_rapport_h_v2
                        LEFT JOIN cafe_cafeiculteur
                            ON unaccent(UPPER(TRIM(cafe_cafeiculteur."CODE")))
                            = unaccent(UPPER(TRIM(cafeiculteurs_rapport_h_v2.code_cafeiculteur)))

                        WHERE
                            ((quantite_ca * 2800) + (quantite_cb * 1400)) > 3000000
                        AND ((quantite_cb * 100) / NULLIF(quantite_ca, 0)) < 15
                        AND type_sdl_ct LIKE 'CT'

                        ORDER BY
                            unaccent(UPPER(TRIM(nom_prenom))),
                            unaccent(UPPER(TRIM(code_cafeiculteur))),
                            ((quantite_ca * 2800) + (quantite_cb * 1400)) DESC;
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

# TAUX ANORMAL < 10 %
class TauxAnormal10PourcentView(APIView):
    pagination_class = PageNumberPagination
    def get(self, request):
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                        SELECT DISTINCT ON (
                            unaccent(UPPER(TRIM(nom_prenom))),
                            unaccent(UPPER(TRIM(code_cafeiculteur)))
                        )

                            nom_prenom AS "NOM PRENOM RH",
                            CONCAT("NOM", ' ',"PRENOM") AS "NOM PRENOM IDENT",
                            code_cafeiculteur AS "CODE RH",
                            "CODE" AS "CODE IDENT",
                            cni AS "CNI",
                            province AS "PROVINCE",
                            commune AS "COMMUNE",
                            colline AS "COLLINE",
                            type_sdl_ct AS "TYPE",
                            sdl_ct AS "SITE",
                          societe AS "SOCIETE",
                            quantite_ca AS "QTE CA",
                            quantite_cb AS "QTE CB",
                            ((quantite_ca * 2800) + (quantite_cb * 1400)) AS "MONTANT_TOTAL",

                            /* 🔹 Taux sécurisé */
                            ((quantite_cb * 100) / NULLIF(quantite_ca, 0)) AS "TAUX",
                          ((15-((quantite_cb * 100) / NULLIF(quantite_ca, 0)))* ((quantite_ca + quantite_cb) * 1400)) AS "MANQUE_A_GAGNER", 

                            /* 🔹 Nombre de champs */
                            (
                                SELECT COUNT(*)
                                FROM public.cafe_cafeiculteur_champs ch
                                WHERE ch."CAFEICULTEUR_ID" = cafe_cafeiculteur."CAFEICULTEUR_ID"
                            ) AS "NB_CHAMPS",

                            /* 🔹 Nombre total de pieds */
                            COALESCE(
                                (
                                    SELECT SUM("NBRE_PIEDS")
                                    FROM public.cafe_cafeiculteur_champs ch
                                    WHERE ch."CAFEICULTEUR_ID" = cafe_cafeiculteur."CAFEICULTEUR_ID"
                                ),
                                cafe_cafeiculteur."NBRE_PIEDS"
                            ) AS "NBRE_PIEDS"

                        FROM public.cafeiculteurs_rapport_h_v2
                        LEFT JOIN cafe_cafeiculteur
                            ON unaccent(UPPER(TRIM(cafe_cafeiculteur."CODE")))
                            = unaccent(UPPER(TRIM(cafeiculteurs_rapport_h_v2.code_cafeiculteur)))

                        WHERE
                            ((quantite_ca * 2800) + (quantite_cb * 1400)) > 3000000
                        AND ((quantite_cb * 100) / NULLIF(quantite_ca, 0)) < 10

                        ORDER BY
                            unaccent(UPPER(TRIM(nom_prenom))),
                            unaccent(UPPER(TRIM(code_cafeiculteur))),
                            ((quantite_ca * 2800) + (quantite_cb * 1400)) DESC;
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

