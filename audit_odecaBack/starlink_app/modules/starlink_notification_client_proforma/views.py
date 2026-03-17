import os
from django.conf import settings
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db import transaction

from other_modules.email_config import send_email_auto
from .models import starlink_notification_client_proforma
from .serializers import StarinkNotificationClientProformaSerializer, StarinkNotificationClientProformaCreateSerializer
from starlink_app.modules.starlink_proforma_client.models import starlink_proforma_client


class StarinkNotificationClientProformaView(APIView):
    """
    POST /starlink/starlink_notification_client_proforma/
    Envoie un email avec pièce jointe au client, enregistre la notification
    et met à jour est_notifier=1 sur le proforma client.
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

        # Résoudre le chemin absolu du document
        attachment = None
        if document_path:
            abs_path = os.path.join(settings.BASE_DIR, document_path.lstrip('/'))
            if os.path.exists(abs_path):
                attachment = abs_path

        # Envoi de l'email
        context = {
            'SUBJECT': data['sujet'],
            'TEMPLATE': 'default_email.html',
            'EMAIL': email_dest,
            'message_contenu': data['body'],
            'ATTACHMENT': attachment,
        }
        email_sent = send_email_auto(context)

        # Enregistrement de la notification
        notification = starlink_notification_client_proforma.objects.create(
            id_proforma_client=proforma,
            userid=data.get('userid'),
            sujet=data['sujet'],
            body=data['body'],
            document_path=document_path,
            email=email_dest,
            est_envoye=email_sent,
        )

        # Mise à jour est_notifier sur le proforma
        starlink_proforma_client.objects.filter(
            id_proforma_client=proforma.id_proforma_client
        ).update(est_notifier=1)

        return Response(
            StarinkNotificationClientProformaSerializer(notification).data,
            status=status.HTTP_201_CREATED
        )


class StarinkNotificationClientProformaListView(APIView):
    """
    GET /starlink/starlink_notification_client_proforma/?id_proforma_client=X
    Retourne l'historique des notifications d'un proforma.
    """

    def get(self, request):
        qs = starlink_notification_client_proforma.objects.all().order_by('-date_envoi')
        id_proforma = request.query_params.get('id_proforma_client')
        if id_proforma:
            qs = qs.filter(id_proforma_client=id_proforma)
        return Response(StarinkNotificationClientProformaSerializer(qs, many=True).data)
