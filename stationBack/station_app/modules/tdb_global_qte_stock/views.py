from .serialisers import I_tdb_global_qte_stockSerializers
from rest_flex_fields.views import FlexFieldsModelViewSet
from .models import tdb_global_qte_stock
from rest_framework.exceptions import ValidationError

from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_framework.filters import SearchFilter as SF
from rest_framework import viewsets

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db import connection


class tdb_global_qte_stockAPIView(viewsets.ReadOnlyModelViewSet):
    queryset = tdb_global_qte_stock.objects.all().order_by('code_societe')
    serializer_class = I_tdb_global_qte_stockSerializers
    filter_backends = [FB,SF]
    filterset_fields = ['code_societe']

    
    def perform_create(self, serializer):
        code_societe = serializer.validated_data.get("code_societe")
        if tdb_global_qte_stock.objects.filter(code_societe__iexact=code_societe).exists():
            raise ValidationError({"detail": "Ce code_societe existe déjà dans le système.","status":"400"})
        serializer.save()
    
class GetCaJournalierAPIView(APIView):
    
    def get(self, request):
        code_societe = request.query_params.get("code_societe")

        try:
            with connection.cursor() as cursor:

                # On lit la VIEW
                cursor.execute("SELECT * FROM get_ca_journalier")
                columns = [col[0] for col in cursor.description]
                rows = cursor.fetchall()

            data = [dict(zip(columns, row)) for row in rows]
            if code_societe:
                data = [d for d in data if d.get("code_societe") == code_societe]

            return Response(data, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        
        
class VolumeVenduJourAPIView(APIView):
    
    def get(self, request):
        code_societe = request.query_params.get("code_societe")

        if not code_societe:
            return Response(
                {"error": "Le paramètre 'code_societe' est obligatoire."},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT SUM(volume_vendu)
                    FROM public.station_pompe_index_final
                    WHERE code_societe = %s
                      AND DATE(date_insertion) = CURRENT_DATE;
                    """,
                    [code_societe]
                )
                volume = cursor.fetchone()[0] or 0

            return Response(
                {
                    "code_societe": code_societe,
                    "volume_vendu_du_jour": float(volume)
                },
                status=status.HTTP_200_OK
            )

        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        
class TopCiterneEnRisqueAPIView(APIView):
    
    def get(self, request):
        code_societe = request.query_params.get("code_societe")

        if not code_societe:
            return Response(
                {"error": "Le paramètre 'code_societe' est obligatoire."},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT *
                    FROM top_citerne_en_risque
                    WHERE code_societe = %s;
                    """,
                    [code_societe]
                )

                columns = [col[0] for col in cursor.description]
                rows = cursor.fetchall()

            data = [dict(zip(columns, row)) for row in rows]

            return Response(
                {
                    "code_societe": code_societe,
                    "top_citerne_en_risque": data
                },
                status=status.HTTP_200_OK
            )

        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)