from rest_framework import viewsets
from .models import starlink_facture_kit
from .serialisers import I_starlink_facture_kitSerializer, J_starlink_facture_kitSerializer


class starlink_facture_kitAPIView(viewsets.ModelViewSet):
    queryset = starlink_facture_kit.objects.all().order_by('-date_insertion')
    serializer_class = J_starlink_facture_kitSerializer
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return I_starlink_facture_kitSerializer
        return J_starlink_facture_kitSerializer
