from rest_framework import viewsets
from .models import starlink_facture_accessoire
from .serialisers import I_starlink_facture_accessoireSerializer, J_starlink_facture_accessoireSerializer


class starlink_facture_accessoireAPIView(viewsets.ModelViewSet):
    queryset = starlink_facture_accessoire.objects.all().order_by('-date_insertion')
    serializer_class = J_starlink_facture_accessoireSerializer
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return I_starlink_facture_accessoireSerializer
        return J_starlink_facture_accessoireSerializer
