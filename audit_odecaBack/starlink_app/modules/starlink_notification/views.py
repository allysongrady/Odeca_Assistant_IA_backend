from rest_framework import viewsets
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django.db.models import Q
from .models import starlink_notification
from .serialisers import J_starlink_notificationSerializer, I_starlink_notificationSerializer
from .filter import starlink_notificationFilter

class starlink_notificationAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = starlink_notification.objects.all()
    serializer_class_read = J_starlink_notificationSerializer
    serializer_class_write = I_starlink_notificationSerializer
    filterset_class = starlink_notificationFilter
    search_fields = []
   
    permit_list_expands = [
        'id_user'
    ]
    
   