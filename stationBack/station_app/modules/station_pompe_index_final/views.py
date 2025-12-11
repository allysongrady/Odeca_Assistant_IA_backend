from gestionUtilisateur.utils import DynamicExpandMixin,CustomPagination
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.filters import SearchFilter as SF
from .filter import station_pompe_index_finalFilter
from .models import station_pompe_index_final
from station_app.modules.station_citerne_stock.models  import station_citerne_stock
from station_app.modules.station_citerne_stock_sortie.serialisers import I_station_citerne_stock_sortieSerializers
from .serialisers import *
from rest_framework.response import Response
from django.db import transaction
from rest_framework import status

class station_pompe_index_finalAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = station_pompe_index_final.objects.all().order_by('-id')
    serializer_class_read = J_station_pompe_index_finalSerializers 
    serializer_class_write = I_station_pompe_index_finalSerializers 
    filter_backends = [FB,SF]
    pagination_class=CustomPagination 
    filterset_class=station_pompe_index_finalFilter
    
    permit_list_expands = [
    'index_initial_id',
    'index_initial_id.user_id',
    'index_initial_id.user_id.profil_id',
    'index_initial_id.user_id.fonction_id',
    'index_initial_id.affectation_id',
    'index_initial_id.affectation_id.shift_id',
    'index_initial_id.affectation_id.pompe_id',
    'index_initial_id.affectation_id.pompe_id.citerne_id',
    'index_initial_id.affectation_id.pompe_id.citerne_id.station_id',
    'index_initial_id.affectation_id.pompe_id.citerne_id.produit_id',
    'index_initial_id.affectation_id.pompe_id.user_id',
    'index_initial_id.affectation_id.pompe_id.user_id.profil_id',
    'index_initial_id.affectation_id.pompe_id.user_id.fonction_id',
    'index_initial_id.affectation_id.pompiste_id',
    'index_initial_id.affectation_id.pompiste_id.profil_id',
    'index_initial_id.affectation_id.pompiste_id.fonction_id',
    'user_id',
    'user_id.profil_id',
    'user_id.fonction_id',
    ]
    
    @transaction.atomic
    def create(self, request, *args, **kwargs):
        try:
            stock=station_citerne_stock.objects.get(citerne_id=request.data.get("citerne_id"))
        except station_citerne_stock.DoesNotExist:
            return Response({"detail":"Stock no trouve pour le citerne_id"},status=status.HTTP_400_BAD_REQUEST)
        
        volume_vendu=float(request.data.get("volume_vendu",0))
        
        if not request.data.get("citerne_id"):
            return Response({"detail":"citerne_id est requis."},status=status.HTTP_400_BAD_REQUEST)
        
        if stock.qte_theorique < volume_vendu:
            return Response({"detail":"la quantite en stock est inferieure au volume vendu."},status=status.HTTP_400_BAD_REQUEST)
        
        data={
            "citerne_id":int(request.data.get("citerne_id")),
            "qte_initiale":stock.qte_theorique,
            "code_societe":request.data.get("code_societe",None),
            "qte_apro":volume_vendu,
            "volume_vendu":volume_vendu,
            "qte_finale":stock.qte_theorique - volume_vendu,
            "user_id":int(request.data.get("user_id")) if request.data.get("user_id") else None,
        }
        _serializer=I_station_citerne_stock_sortieSerializers(data=data)
        _serializer.is_valid(raise_exception=True)
        _serializer.save()
        
        serializer = self.serializer_class_write(data=request.data)
        serializer.is_valid(raise_exception=True)
        index_final = serializer.save()
        
        stock.qte_theorique=stock.qte_theorique - volume_vendu
        stock.save()
        return Response(self.serializer_class_read(index_final).data,status=status.HTTP_201_CREATED)
   
   