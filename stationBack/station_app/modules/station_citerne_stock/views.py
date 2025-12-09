from station_app.modules.station_citerne_stock_entree.serialisers import I_station_citerne_stock_entreeSerializers
from gestionUtilisateur.utils import DynamicExpandMixin,CustomPagination
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.filters import SearchFilter as SF
from django.views.decorators.csrf import csrf_exempt
from .filter import station_citerne_stockFilter
from rest_framework.response import Response
from .models import station_citerne_stock
from rest_framework import status
from django.db import transaction
from .serialisers import *

class station_citerne_stockAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = station_citerne_stock.objects.all().order_by('-id')
    serializer_class_read = J_station_citerne_stockSerializers 
    serializer_class_write = I_station_citerne_stockSerializers 
    filter_backends = [FB,SF]
    pagination_class=CustomPagination 
    filterset_class=station_citerne_stockFilter
    search_fields = [
    'citerne_id__station_id__code_societe',
    'citerne_id__station_id__description', 
    'citerne_id__produit_id__description', 
    ]
    
    permit_list_expands = [
    'citerne_id',
    'citerne_id.station_id',
    'citerne_id.produit_id',
    ]
    
    @transaction.atomic
    def create(self, request, *args, **kwargs):
        serializer = self.serializer_class_write(data=request.data)
        serializer.is_valid(raise_exception=True)

        citerne = serializer.validated_data["citerne_id"]
        qte_apro = serializer.validated_data.get("qte_theorique", 0)
        is_verification=None

        try:
            stock = station_citerne_stock.objects.get(citerne_id=citerne)
            is_verification=1
        except station_citerne_stock.DoesNotExist:
            stock = station_citerne_stock.objects.create(citerne_id=citerne,qte_theorique=request.data.get("qte_theorique",0),)
            
        qte_initiale = stock.qte_theorique if is_verification==1 else 0
        qte_finale = qte_initiale + qte_apro
        

        stock.qte_theorique = qte_finale
        stock.save()

        # ----------------------------
        # 3) Historique
        # ----------------------------
        
        ser = I_station_citerne_stock_entreeSerializers(
        data={
            "qte_initiale": qte_initiale,
            "qte_apro": qte_apro,
            "qte_finale": qte_finale,
            **request.data
        }
    )

        ser.is_valid(raise_exception=True)
        ser.save()


        return Response(self.serializer_class_read(stock).data,status=status.HTTP_201_CREATED)