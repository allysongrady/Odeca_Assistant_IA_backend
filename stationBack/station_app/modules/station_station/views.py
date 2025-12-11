from datetime import date
from django.db.models import Max
from .models import station_station
from .serialisers import I_station_stationSerializers,Station_societeSerializer
from rest_framework.exceptions import ValidationError
from rest_flex_fields.views import FlexFieldsModelViewSet
from mixin import DynamicExpandMixin,CustomPagination
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_framework.filters import SearchFilter as SF

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import station_station

class station_stationAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = station_station.objects.all().order_by('-id')
    serializer_class = I_station_stationSerializers
    pagination_class=CustomPagination
    filter_backends = [FB]
    filterset_fields = ["code_societe"]

    def perform_create(self, serializer):
        last_id = station_station.objects.aggregate(max_id=Max('id'))["max_id"]
        next_id = (last_id + 1) if last_id else 1
        code_numero = str(next_id).zfill(4)

        today = date.today()
        code = f"UID{today.strftime('%d')}{today.strftime('%m')}{code_numero}"
        serializer.save(code=code)
        


class station_societeAPIView(FlexFieldsModelViewSet):
    queryset = station_station.objects.all().order_by('-id')
    serializer_class = Station_societeSerializer
    filter_backends = [FB,SF]
    pagination_class=CustomPagination
    filterset_fields = ["code_societe"]
    search_fields = ['description', 'description']  

# class StationWithSocieteAPIView(APIView):

#     def get(self, request, station_id):
#         try:
#             station = station_station.objects.filter(id=station_id).first()

#             if not station:
#                 return Response(
#                     {"error": "Station introuvable"},
#                     status=status.HTTP_404_NOT_FOUND
#                 )

#             serialized = Station_societeSerializer(station).data

#             return Response(serialized, status=status.HTTP_200_OK)

#         except Exception as e:
#             return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)


# class AllStationsWithSocieteAPIView(APIView):
    
#     def get(self, request):
#         try:
#             stations = station_station.objects.all()

#             serialized = Station_societeSerializer(stations, many=True).data

#             return Response(serialized, status=status.HTTP_200_OK)

#         except Exception as e:
#             return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        
        
