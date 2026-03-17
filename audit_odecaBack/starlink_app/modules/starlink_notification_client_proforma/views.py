import os
from django.conf import settings
from rest_framework.views import APIView
from rest_framework.generics import ListAPIView
from rest_framework.response import Response
from rest_framework import status, filters
from django.db import transaction
from django_filters import rest_framework as django_filters
from django_filters.rest_framework import DjangoFilterBackend

from other_modules.email_config import send_email_auto
from .models import starlink_notification_client_proforma
from .serializers import StarinkNotificationClientProformaSerializer, StarinkNotificationClientProformaCreateSerializer
from starlink_app.modules.starlink_proforma_client.models import starlink_proforma_client


class StarinkNotificationClientProformaFilter(django_filters.FilterSet):
    date_envoi = django_filters.DateFilter(field_name='date_envoi', lookup_expr='date')
    date_envoi__gte = django_filters.DateFilter(field_name='date_envoi', lookup_expr='gte')
    date_envoi__lte = django_filters.DateFilter(field_name='date_envoi', lookup_expr='lte')

    class Meta:
        model = starlink_notification_client_proforma
        fields = ['id_proforma_client', 'userid', 'est_envoye', 'email']


class StarinkNotificationClientProformaView(APIView):
    """
    POST /starlink/starlink_notification_client_proforma/
    """

    @transaction.atomic
    def post(self, request):
        serializer = StarinkNotificationClientProformaCreateSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        data = serializer.validated_data
        proforma = data['id_proforma_client']
        email_dest = data.get('email') or proforma.email_client
        document_path = data.get('document_path')

        attachment = None
        if document_path:
            abs_path = os.path.join(settings.BASE_DIR, document_path.lstrip('/'))
            if os.path.exists(abs_path):
                attachment = abs_path

        context = {
            'SUBJECT': data['sujet'],
            'TEMPLATE': 'default_email.html',
            'EMAIL': email_dest,
            'message_contenu': data['body'],
            'ATTACHMENT': attachment,
        }
        email_sent = send_email_auto(context)

        notification = starlink_notification_client_proforma.objects.create(
            id_proforma_client=proforma,
            userid=data.get('userid'),
            sujet=data['sujet'],
            body=data['body'],
            document_path=document_path,
            email=email_dest,
            est_envoye=email_sent,
        )

        starlink_proforma_client.objects.filter(
            id_proforma_client=proforma.id_proforma_client
        ).update(est_notifier=1)

        return Response(
            StarinkNotificationClientProformaSerializer(notification).data,
            status=status.HTTP_201_CREATED
        )


class StarinkNotificationClientProformaListView(ListAPIView):
    """
    GET /starlink/starlink_notification_client_proforma/list/
    Filtres : id_proforma_client, userid, est_envoye, email, date_envoi, date_envoi__gte, date_envoi__lte
    Recherche : ?search=...  (sujet, email)
    Tri : ?ordering=date_envoi ou ?ordering=-date_envoi
    """
    serializer_class = StarinkNotificationClientProformaSerializer
    queryset = starlink_notification_client_proforma.objects.all().order_by('-date_envoi')
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = StarinkNotificationClientProformaFilter
    search_fields = ['sujet', 'email', 'body']
    ordering_fields = ['date_envoi', 'id_notification', 'id_proforma_client']

