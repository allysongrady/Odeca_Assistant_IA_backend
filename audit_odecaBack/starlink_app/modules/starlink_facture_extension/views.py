from rest_framework import viewsets
from .models import starlink_facture_extension
from .serialisers import I_starlink_facture_extensionSerializer, J_starlink_facture_extensionSerializer


class starlink_facture_extensionAPIView(viewsets.ModelViewSet):
    queryset = starlink_facture_extension.objects.all()
    serializer_class = J_starlink_facture_extensionSerializer
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return I_starlink_facture_extensionSerializer
        return J_starlink_facture_extensionSerializer
