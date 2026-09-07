from rest_framework import viewsets
from .models import starlink_facture_autre_frais
from .serialisers import I_starlink_facture_autre_fraisSerializer, J_starlink_facture_autre_fraisSerializer


class starlink_facture_autre_fraisAPIView(viewsets.ModelViewSet):
    queryset = starlink_facture_autre_frais.objects.all()
    serializer_class = J_starlink_facture_autre_fraisSerializer
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return I_starlink_facture_autre_fraisSerializer
        return J_starlink_facture_autre_fraisSerializer
