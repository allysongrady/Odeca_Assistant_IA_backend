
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
# class TauxNormalCTView(APIView):
#     pagination_class = PageNumberPagination
#     def get(self, request):
#         try:
#             with connection.cursor() as cursor:
#                 cursor.execute("""
#                     SELECT DISTINCT ON (
#                         unaccent(UPPER(TRIM(nom_prenom))),
#                         unaccent(UPPER(TRIM(code_cafeiculteur)))
#                     )

#                         nom_prenom AS "NOM PRENOM RH",
#                         CONCAT("NOM", ' ',"PRENOM") AS "NOM PRENOM IDENT",
#                         code_cafeiculteur AS "CODE RH",
#                         "CODE" AS "CODE IDENT",
#                         cni AS "CNI",
#                         province AS "PROVINCE",
#                         commune AS "COMMUNE",
#                         colline AS "COLLINE",
#                         type_sdl_ct AS "TYPE",
#                         sdl_ct AS "SITE",
#                       societe AS "SOCIETE",
#                         quantite_ca AS "QTE CA",
#                         quantite_cb AS "QTE CB",
#                         ((quantite_ca * 2800) + (quantite_cb * 1400)) AS "MONTANT_TOTAL",

#                         /* 🔹 Taux sécurisé */
#                         ((quantite_cb * 100) / NULLIF(quantite_ca, 0)) AS "TAUX",

#                         /* 🔹 Nombre de champs */
#                         (
#                             SELECT COUNT(*)
#                             FROM public.cafe_cafeiculteur_champs ch
#                             WHERE ch."CAFEICULTEUR_ID" = cafe_cafeiculteur."CAFEICULTEUR_ID"
#                         ) AS "NB_CHAMPS",

#                         /* 🔹 Nombre total de pieds */
#                         COALESCE(
#                             (
#                                 SELECT SUM("NBRE_PIEDS")
#                                 FROM public.cafe_cafeiculteur_champs ch
#                                 WHERE ch."CAFEICULTEUR_ID" = cafe_cafeiculteur."CAFEICULTEUR_ID"
#                             ),
#                             cafe_cafeiculteur."NBRE_PIEDS"
#                         ) AS "NBRE_PIEDS"

#                     FROM public.cafeiculteurs_rapport_h_v2
#                     LEFT JOIN cafe_cafeiculteur
#                         ON unaccent(UPPER(TRIM(cafe_cafeiculteur."CODE")))
#                         = unaccent(UPPER(TRIM(cafeiculteurs_rapport_h_v2.code_cafeiculteur)))

#                     WHERE
#                         ((quantite_ca * 2800) + (quantite_cb * 1400)) > 3000000
#                     AND ((quantite_cb * 100) / NULLIF(quantite_ca, 0)) >= 15
#                     AND type_sdl_ct LIKE 'CT'

#                     ORDER BY
#                         unaccent(UPPER(TRIM(nom_prenom))),
#                         unaccent(UPPER(TRIM(code_cafeiculteur))),
#                         ((quantite_ca * 2800) + (quantite_cb * 1400)) DESC;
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

#===============================================
class TauxNormalCTView(APIView):
    pagination_class = PageNumberPagination

    def get(self, request):
        type_sdl_ct = request.GET.get('type_sdl_ct')  # CT / SDL
        sdl_ct = request.GET.get('sdl_ct')            # SITE
        societe = request.GET.get('societe')            # SOCIETE


        where_clauses = [
            "((quantite_ca * 2800) + (quantite_cb * 1400)) > 3000000",
            "((quantite_cb * 100) / NULLIF(quantite_ca, 0)) >= 15"
        ]

        params = []

        # 🔹 Filtres dynamiques
        if type_sdl_ct:
            where_clauses.append("type_sdl_ct = %s")
            params.append(type_sdl_ct)

        if sdl_ct:
            where_clauses.append("sdl_ct = %s")
            params.append(sdl_ct)

        if societe:
            where_clauses.append("societe = %s")
            params.append(societe)    

        where_sql = " AND ".join(where_clauses)

        try:
            with connection.cursor() as cursor:
                cursor.execute(f"""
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

                        ((quantite_cb * 100) / NULLIF(quantite_ca, 0)) AS "TAUX",

                        (
                            SELECT COUNT(*)
                            FROM public.cafe_cafeiculteur_champs ch
                            WHERE ch."CAFEICULTEUR_ID" = cafe_cafeiculteur."CAFEICULTEUR_ID"
                        ) AS "NB_CHAMPS",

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

                    WHERE {where_sql}

                    ORDER BY
                        unaccent(UPPER(TRIM(nom_prenom))),
                        unaccent(UPPER(TRIM(code_cafeiculteur))),
                        ((quantite_ca * 2800) + (quantite_cb * 1400)) DESC;
                """, params)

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
                {'error': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

#===============================================
# Taux anormal SDL
# class TauxAnormalSDLView(APIView):
#     pagination_class = PageNumberPagination
#     def get(self, request):
#         try:
#             with connection.cursor() as cursor:
#                 cursor.execute("""
#                         SELECT DISTINCT ON (
#                             unaccent(UPPER(TRIM(nom_prenom))),
#                             unaccent(UPPER(TRIM(code_cafeiculteur)))
#                         )

#                             nom_prenom AS "NOM PRENOM RH",
#                             CONCAT("NOM", ' ',"PRENOM") AS "NOM PRENOM IDENT",
#                             code_cafeiculteur AS "CODE RH",
#                             "CODE" AS "CODE IDENT",
#                             cni AS "CNI",
#                             province AS "PROVINCE",
#                             commune AS "COMMUNE",
#                             colline AS "COLLINE",
#                             type_sdl_ct AS "TYPE",
#                             sdl_ct AS "SITE",
#                           societe AS "SOCIETE",
#                             quantite_ca AS "QTE CA",
#                             quantite_cb AS "QTE CB",
#                             ((quantite_ca * 2800) + (quantite_cb * 1400)) AS "MONTANT_TOTAL",

#                             /* 🔹 Taux sécurisé */
#                             ((quantite_cb * 100) / NULLIF(quantite_ca, 0)) AS "TAUX",
#                           ((15-((quantite_cb * 100) / NULLIF(quantite_ca, 0)))* ((quantite_ca + quantite_cb) * 1400)) AS "MANQUE_A_GAGNER", 

#                             /* 🔹 Nombre de champs */
#                             (
#                                 SELECT COUNT(*)
#                                 FROM public.cafe_cafeiculteur_champs ch
#                                 WHERE ch."CAFEICULTEUR_ID" = cafe_cafeiculteur."CAFEICULTEUR_ID"
#                             ) AS "NB_CHAMPS",

#                             /* 🔹 Nombre total de pieds */
#                             COALESCE(
#                                 (
#                                     SELECT SUM("NBRE_PIEDS")
#                                     FROM public.cafe_cafeiculteur_champs ch
#                                     WHERE ch."CAFEICULTEUR_ID" = cafe_cafeiculteur."CAFEICULTEUR_ID"
#                                 ),
#                                 cafe_cafeiculteur."NBRE_PIEDS"
#                             ) AS "NBRE_PIEDS"

#                         FROM public.cafeiculteurs_rapport_h_v2
#                         LEFT JOIN cafe_cafeiculteur
#                             ON unaccent(UPPER(TRIM(cafe_cafeiculteur."CODE")))
#                             = unaccent(UPPER(TRIM(cafeiculteurs_rapport_h_v2.code_cafeiculteur)))

#                         WHERE
#                             ((quantite_ca * 2800) + (quantite_cb * 1400)) > 3000000
#                         AND ((quantite_cb * 100) / NULLIF(quantite_ca, 0)) < 15
#                         AND type_sdl_ct LIKE 'CT'

#                         ORDER BY
#                             unaccent(UPPER(TRIM(nom_prenom))),
#                             unaccent(UPPER(TRIM(code_cafeiculteur))),
#                             ((quantite_ca * 2800) + (quantite_cb * 1400)) DESC;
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

class TauxAnormalSDLView(APIView):
    pagination_class = PageNumberPagination

    def get(self, request):
        type_sdl_ct = request.GET.get('type_sdl_ct')  # CT / SDL
        sdl_ct = request.GET.get('sdl_ct')            # SITE
        societe = request.GET.get('societe')            # SOCIETE


        where_clauses = [
            "((quantite_ca * 2800) + (quantite_cb * 1400)) > 3000000",
            "((quantite_cb * 100) / NULLIF(quantite_ca, 0)) < 15"
        ]

        params = []

        # 🔹 Filtres dynamiques
        if type_sdl_ct:
            where_clauses.append("type_sdl_ct = %s")
            params.append(type_sdl_ct)

        if sdl_ct:
            where_clauses.append("sdl_ct = %s")
            params.append(sdl_ct)

        if societe:
            where_clauses.append("societe = %s")
            params.append(societe)    

        where_sql = " AND ".join(where_clauses)

        try:
            with connection.cursor() as cursor:
                cursor.execute(f"""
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

                            ((quantite_cb * 100) / NULLIF(quantite_ca, 0)) AS "TAUX",

                            ((15 - ((quantite_cb * 100) / NULLIF(quantite_ca, 0)))
                             * ((quantite_ca + quantite_cb) * 1400)) AS "MANQUE_A_GAGNER",

                            (
                                SELECT COUNT(*)
                                FROM public.cafe_cafeiculteur_champs ch
                                WHERE ch."CAFEICULTEUR_ID" = cafe_cafeiculteur."CAFEICULTEUR_ID"
                            ) AS "NB_CHAMPS",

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

                        WHERE {where_sql}

                        ORDER BY
                            unaccent(UPPER(TRIM(nom_prenom))),
                            unaccent(UPPER(TRIM(code_cafeiculteur))),
                            ((quantite_ca * 2800) + (quantite_cb * 1400)) DESC;
                """, params)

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
                {'error': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )




#========================================================================
# TAUX ANORMAL < 10 %
# class TauxAnormal10PourcentView(APIView):
#     pagination_class = PageNumberPagination
#     def get(self, request):
#         try:
#             with connection.cursor() as cursor:
#                 cursor.execute("""
#                         SELECT DISTINCT ON (
#                             unaccent(UPPER(TRIM(nom_prenom))),
#                             unaccent(UPPER(TRIM(code_cafeiculteur)))
#                         )

#                             nom_prenom AS "NOM PRENOM RH",
#                             CONCAT("NOM", ' ',"PRENOM") AS "NOM PRENOM IDENT",
#                             code_cafeiculteur AS "CODE RH",
#                             "CODE" AS "CODE IDENT",
#                             cni AS "CNI",
#                             province AS "PROVINCE",
#                             commune AS "COMMUNE",
#                             colline AS "COLLINE",
#                             type_sdl_ct AS "TYPE",
#                             sdl_ct AS "SITE",
#                           societe AS "SOCIETE",
#                             quantite_ca AS "QTE CA",
#                             quantite_cb AS "QTE CB",
#                             ((quantite_ca * 2800) + (quantite_cb * 1400)) AS "MONTANT_TOTAL",

#                             /* 🔹 Taux sécurisé */
#                             ((quantite_cb * 100) / NULLIF(quantite_ca, 0)) AS "TAUX",
#                           ((15-((quantite_cb * 100) / NULLIF(quantite_ca, 0)))* ((quantite_ca + quantite_cb) * 1400)) AS "MANQUE_A_GAGNER", 

#                             /* 🔹 Nombre de champs */
#                             (
#                                 SELECT COUNT(*)
#                                 FROM public.cafe_cafeiculteur_champs ch
#                                 WHERE ch."CAFEICULTEUR_ID" = cafe_cafeiculteur."CAFEICULTEUR_ID"
#                             ) AS "NB_CHAMPS",

#                             /* 🔹 Nombre total de pieds */
#                             COALESCE(
#                                 (
#                                     SELECT SUM("NBRE_PIEDS")
#                                     FROM public.cafe_cafeiculteur_champs ch
#                                     WHERE ch."CAFEICULTEUR_ID" = cafe_cafeiculteur."CAFEICULTEUR_ID"
#                                 ),
#                                 cafe_cafeiculteur."NBRE_PIEDS"
#                             ) AS "NBRE_PIEDS"

#                         FROM public.cafeiculteurs_rapport_h_v2
#                         LEFT JOIN cafe_cafeiculteur
#                             ON unaccent(UPPER(TRIM(cafe_cafeiculteur."CODE")))
#                             = unaccent(UPPER(TRIM(cafeiculteurs_rapport_h_v2.code_cafeiculteur)))

#                         WHERE
#                             ((quantite_ca * 2800) + (quantite_cb * 1400)) > 3000000
#                         AND ((quantite_cb * 100) / NULLIF(quantite_ca, 0)) < 10

#                         ORDER BY
#                             unaccent(UPPER(TRIM(nom_prenom))),
#                             unaccent(UPPER(TRIM(code_cafeiculteur))),
#                             ((quantite_ca * 2800) + (quantite_cb * 1400)) DESC;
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

class TauxAnormal10PourcentView(APIView):
    pagination_class = PageNumberPagination

    def get(self, request):
        type_sdl_ct = request.GET.get('type_sdl_ct')  # CT / SDL
        sdl_ct = request.GET.get('sdl_ct')            # SITE
        societe = request.GET.get('societe')            # SOCIETE

        where_clauses = [
            "((quantite_ca * 2800) + (quantite_cb * 1400)) > 3000000",
            "((quantite_cb * 100) / NULLIF(quantite_ca, 0)) < 10"
        ]

        params = []

        # 🔹 Filtres dynamiques
        if type_sdl_ct:
            where_clauses.append("type_sdl_ct = %s")
            params.append(type_sdl_ct)

        if sdl_ct:
            where_clauses.append("sdl_ct = %s")
            params.append(sdl_ct)

        if societe:
            where_clauses.append("societe = %s")
            params.append(societe)

        where_sql = " AND ".join(where_clauses)

        try:
            with connection.cursor() as cursor:
                cursor.execute(f"""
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

                            ((quantite_cb * 100) / NULLIF(quantite_ca, 0)) AS "TAUX",

                            ((15 - ((quantite_cb * 100) / NULLIF(quantite_ca, 0)))
                             * ((quantite_ca + quantite_cb) * 1400)) AS "MANQUE_A_GAGNER",

                            (
                                SELECT COUNT(*)
                                FROM public.cafe_cafeiculteur_champs ch
                                WHERE ch."CAFEICULTEUR_ID" = cafe_cafeiculteur."CAFEICULTEUR_ID"
                            ) AS "NB_CHAMPS",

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

                        WHERE {where_sql}

                        ORDER BY
                            unaccent(UPPER(TRIM(nom_prenom))),
                            unaccent(UPPER(TRIM(code_cafeiculteur))),
                            ((quantite_ca * 2800) + (quantite_cb * 1400)) DESC;
                """, params)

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
                {'error': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


#===============================================================
#===============================================================
#===============================================================
class NombreCafeiculteursView(APIView):
    pagination_class = PageNumberPagination

    def get(self, request):
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT COUNT(*) AS nbr_cafeiculteurs
                    FROM public.cafe_cafeiculteur
                    WHERE "IS_DOUBLON" = 0
                """)
                columns = [col[0] for col in cursor.description]
                results = [dict(zip(columns, row)) for row in cursor.fetchall()]

            return Response(results, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

#==============================================================
class NombreCafeiculteursVenduView(APIView):
    def get(self, request):
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT COUNT(DISTINCT "CODE_CAFEICULTEUR") AS nbr_cafeiculteurs_vendu
                    FROM public.cafe_site_achat
                    WHERE "IS_DOUBLON" = 0
                """)
                columns = [col[0] for col in cursor.description]
                results = [dict(zip(columns, row)) for row in cursor.fetchall()]

            return Response(results, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
#===============================================================
class NombreTransactionsView(APIView):
    def get(self, request):
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT 
                        COUNT(*) AS nbr_transactions,
                        SUM("QTE_A")/1000 AS qte_ca,
                        SUM("QTE_B")/1000 AS qte_cb,
                        (SUM("QTE_A") + SUM("QTE_B"))/1000 AS qte_total
                    FROM public.cafe_site_achat
                """)
                columns = [col[0] for col in cursor.description]
                results = [dict(zip(columns, row)) for row in cursor.fetchall()]

            return Response(results, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
#===============================================================
class RHGlobaleView(APIView):
    def get(self, request):
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT 
                        COUNT(*) AS cafeiculteur_rh,
                        SUM("quantite_ca")/1000 AS qt_ca,
                        SUM("quantite_cb")/1000 AS qt_cb,
                        (SUM("quantite_ca") + SUM("quantite_cb"))/1000 AS qt_total
                    FROM public.cafeiculteurs_rapport_h
                """)
                columns = [col[0] for col in cursor.description]
                results = [dict(zip(columns, row)) for row in cursor.fetchall()]

            return Response(results, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
#===============================================================
class RHOkView(APIView):
    def get(self, request):
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT 
                        COUNT(*) AS cafeiculteur_rh,
                        SUM("quantite_ca")/1000 AS qt_ca,
                        SUM("quantite_cb")/1000 AS qt_cb,
                        (SUM("quantite_ca") + SUM("quantite_cb"))/1000 AS qt_total
                    FROM public.cafeiculteurs_rapport_h
                    WHERE "is_existe" = 'OUI'
                      AND "coherent" = 'OUI'
                """)
                columns = [col[0] for col in cursor.description]
                results = [dict(zip(columns, row)) for row in cursor.fetchall()]

            return Response(results, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
#===============================================================
class RHNotInBDDView(APIView):
    def get(self, request):
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT COUNT(*) AS rh_not_in_bdd
                    FROM public.cafeiculteurs_rapport_h h
                    WHERE h.code_cafeiculteur IS NOT NULL
                      AND NOT EXISTS (
                          SELECT 1
                          FROM cafe_site_achat a
                          WHERE a."CODE_CAFEICULTEUR" IS NOT NULL
                            AND UPPER(REPLACE(a."CODE_CAFEICULTEUR", ' ', '')) =
                                UPPER(REPLACE(h."code_cafeiculteur", ' ', ''))
                      )
                """)
                columns = [col[0] for col in cursor.description]
                results = [dict(zip(columns, row)) for row in cursor.fetchall()]

            return Response(results, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
#===============================================================
class RHGapView(APIView):
    def get(self, request):
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT 
                        COUNT(*) AS cafeiculteur_rh,
                        SUM("quantite_ca")/1000 AS qt_ca,
                        SUM("quantite_cb")/1000 AS qt_cb,
                        (SUM("quantite_ca") + SUM("quantite_cb"))/1000 AS qt_total
                    FROM public.cafeiculteurs_rapport_h
                    WHERE "is_existe" = 'OUI'
                      AND "coherent" = 'NON'
                """)
                columns = [col[0] for col in cursor.description]
                results = [dict(zip(columns, row)) for row in cursor.fetchall()]

            return Response(results, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
#===============================================================
class TauxTraitementView(APIView):
    def get(self, request):
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT 
                        (COUNT(*) * 100) / (
                            SELECT COUNT(DISTINCT "CODE_CAFEICULTEUR")
                            FROM public.cafe_site_achat
                            WHERE "IS_DOUBLON" = 0
                        ) AS traites
                    FROM public.cafeiculteurs_rapport_h
                """)
                columns = [col[0] for col in cursor.description]
                results = [dict(zip(columns, row)) for row in cursor.fetchall()]

            return Response(results, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
#===============================================================
class SDLInscritsAchatsView(APIView):
    def get(self, request):
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT COUNT(*) AS nbr
                    FROM public.cafe_site
                    WHERE "CONFIRM" = 1
                      AND "SITE_ID" IN (
                          SELECT "SITE_ID" FROM cafe_site_achat
                      )
                """)
                columns = [col[0] for col in cursor.description]
                results = [dict(zip(columns, row)) for row in cursor.fetchall()]

            return Response(results, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
#===============================================================
class RHCodeAvecEspaceView(APIView):
    pagination_class = PageNumberPagination

    def get(self, request):
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT 
                        h."code_cafeiculteur",
                        h.is_existe,
                        h.coherent
                    FROM public.cafeiculteurs_rapport_h h
                    JOIN cafe_site_achat a
                      ON UPPER(a."CODE_CAFEICULTEUR") =
                         UPPER(REPLACE(h."code_cafeiculteur", ' ', ''))
                    WHERE h."code_cafeiculteur" ~ '^[^ ]+ [^ ]+$'
                       OR h."code_cafeiculteur" ~ '\\s{2,}'
                """)
                columns = [col[0] for col in cursor.description]
                results = [dict(zip(columns, row)) for row in cursor.fetchall()]

            paginator = self.pagination_class()
            paginated = paginator.paginate_queryset(results, request)
            return paginator.get_paginated_response({
                'count': len(results),
                'results': paginated
            })

        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
#===============================================================
class RHCodeNettoyeView(APIView):
    pagination_class = PageNumberPagination

    def get(self, request):
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT 
                        REPLACE("code_cafeiculteur", ' ', '') AS code_cafeiculteur_nettoye
                    FROM public.cafeiculteurs_rapport_h
                    WHERE "code_cafeiculteur" ~ '^[^ ]+ [^ ]+$'
                       OR "code_cafeiculteur" ~ '\\s{2,}'
                """)
                columns = [col[0] for col in cursor.description]
                results = [dict(zip(columns, row)) for row in cursor.fetchall()]

            paginator = self.pagination_class()
            paginated = paginator.paginate_queryset(results, request)
            return paginator.get_paginated_response({
                'count': len(results),
                'results': paginated
            })

        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
#===============================================================
class SDLCTRecusView(APIView):
    def get(self, request):
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT 
                        t."TYPE_SITE_DESCR",
                        COUNT(*) AS nbr
                    FROM public.cafe_site s
                    JOIN cafe_site_type t
                      ON t."TYPE_SITE_ID" = s."TYPE_SITE_ID"
                    GROUP BY t."TYPE_SITE_DESCR"
                """)
                columns = [col[0] for col in cursor.description]
                results = [dict(zip(columns, row)) for row in cursor.fetchall()]

            return Response(results, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
#===============================================================
class SDLCTInscritsView(APIView):
    def get(self, request):
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT 
                        t."TYPE_SITE_DESCR",
                        COUNT(*) AS nbr
                    FROM public.cafe_site s
                    JOIN cafe_site_type t
                      ON t."TYPE_SITE_ID" = s."TYPE_SITE_ID"
                    WHERE s."CONFIRM" = 1
                    GROUP BY t."TYPE_SITE_DESCR"
                """)
                columns = [col[0] for col in cursor.description]
                results = [dict(zip(columns, row)) for row in cursor.fetchall()]

            return Response(results, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
#===============================================================
class SDLCTInscritsTotalView(APIView):
    def get(self, request):
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT COUNT(*) AS nbr
                    FROM public.cafe_site s
                    JOIN cafe_site_type t
                      ON t."TYPE_SITE_ID" = s."TYPE_SITE_ID"
                    WHERE s."CONFIRM" = 1
                """)
                columns = [col[0] for col in cursor.description]
                results = [dict(zip(columns, row)) for row in cursor.fetchall()]

            return Response(results, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
#===============================================================
class SDLAchatSansInscritView(APIView):
    def get(self, request):
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT COUNT(DISTINCT a."SITE_ID") AS nbr
                    FROM cafe_site_achat a
                    WHERE a."SITE_ID" NOT IN (
                        SELECT s."SITE_ID"
                        FROM public.cafe_site s
                        WHERE s."CONFIRM" = 1
                    )
                """)
                columns = [col[0] for col in cursor.description]
                results = [dict(zip(columns, row)) for row in cursor.fetchall()]

            return Response(results, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
#===============================================================
class SDLAchatAvecRHView(APIView):
    pagination_class = PageNumberPagination

    def get(self, request):
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT DISTINCT a."SITE_ID"
                    FROM cafe_site_achat a
                    WHERE a."SITE_ID" IN (
                        SELECT u."SITE_ID"
                        FROM public.user_submit_file u
                    )
                """)
                columns = [col[0] for col in cursor.description]
                results = [dict(zip(columns, row)) for row in cursor.fetchall()]

            paginator = self.pagination_class()
            paginated = paginator.paginate_queryset(results, request)
            return paginator.get_paginated_response({
                'count': len(results),
                'results': paginated
            })

        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
#===============================================================
