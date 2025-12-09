from gestionUtilisateur.utils import DynamicExpandMixin,CustomPagination
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.filters import SearchFilter as SF
from .filter import station_prix_produitFilter
from .models import station_prix_produit
from station_app.modules.station_prix_produit_historique.serialisers import I_station_prix_produit_historiqueSerializers
from .serialisers import *
from rest_framework.response import Response
from django.db import transaction
from rest_framework import status

class station_prix_produitAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = station_prix_produit.objects.all().order_by('-id')
    serializer_class_read = J_station_prix_produitSerializers 
    serializer_class_write = I_station_prix_produitSerializers 
    filter_backends = [FB,SF]
    pagination_class=CustomPagination 
    filterset_class=station_prix_produitFilter
    
    permit_list_expands = [        
        'produit_id',
        'station_id',
        'devise_id',
    ]

    search_fields = [
        'produit_id__description', 
        'station_id__code_societe',
        'station_id__description', 
        'station_id__code',        
        'devise_id__description',  
        'code_societe',
    ]
    
    @transaction.atomic
    def create(self, request, *args, **kwargs):
        try:
            data=request.data.copy()
            station_prix_produit_=station_prix_produit.objects.get(produit_id=request.data['produit_id'],station_id=request.data['station_id'],code_societe=request.data['code_societe'])
            data["prix_unitaire_old"]=station_prix_produit_.prix_unitaire
            
            serializer=I_station_prix_produit_historiqueSerializers(data=data)
            serializer.is_valid(raise_exception=True)
            _station_prix_produit=serializer.save()
            
            station_prix_produit_.prix_unitaire=request.data.get("prix_unitaire_new")
            station_prix_produit_.save()
            return Response(self.serializer_class_read(_station_prix_produit).data)
        
        except station_prix_produit.DoesNotExist:
            data=request.data.copy()
            serializer=I_station_prix_produit_historiqueSerializers(data=request.data)
            serializer.is_valid(raise_exception=True)
            serializer.save()
            
            data['prix_unitaire']=request.data.get("prix_unitaire_new")
            serializer_ = self.serializer_class_write(data=data)
            serializer_.is_valid(raise_exception=True)
            _station_prix_produit = serializer_.save()
            return Response(self.serializer_class_read(_station_prix_produit).data)
        
        except Exception as e:
            return Response({"detail":str(e)},status=status.HTTP_400_BAD_REQUEST)