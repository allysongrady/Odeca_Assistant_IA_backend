from rest_framework import viewsets
from .models import starlink_facture_abonnement
from .serialisers import I_starlink_facture_abonnementSerializer, J_starlink_facture_abonnementSerializer


class starlink_facture_abonnementAPIView(viewsets.ModelViewSet):
    queryset = starlink_facture_abonnement.objects.all().order_by('-date_insertion')
    serializer_class = J_starlink_facture_abonnementSerializer
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return I_starlink_facture_abonnementSerializer
        return J_starlink_facture_abonnementSerializer
