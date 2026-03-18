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

    @transaction.atomic
    def post(self, request):
        serializer = StarinkNotificationClientProformaCreateSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        data = serializer.validated_data

        # Récupérer le proforma
        try:
            proforma = starlink_proforma_client.objects.get(id_proforma_client=data['id_proforma_client'])
        except starlink_proforma_client.DoesNotExist:
            return Response({'id_proforma_client': 'Proforma introuvable.'}, status=status.HTTP_404_NOT_FOUND)

        email_dest = data.get('email') or proforma.email_client

        # Texte fixe
        sujet = f"Votre proforma Starlink – Réf. {proforma.reference_proforma}"
        body = (
            f"Madame, Monsieur {proforma.nom_client},\n\n"
            f"Veuillez trouver ci-joint votre proforma Starlink (réf. {proforma.reference_proforma}).\n\n"
            f"Pour toute question, n'hésitez pas à nous contacter.\n\n"
            f"Cordialement,\nMediabox – Service Starlink"
        )

        # Gérer le fichier uploadé
        document_file = data.get('document')
        attachment = None
        document_path = None

        if document_file:
            import os
            upload_dir = os.path.join(settings.MEDIA_ROOT, 'proformas')
            os.makedirs(upload_dir, exist_ok=True)
            file_ext = os.path.splitext(document_file.name)[1]
            file_name = f"proforma_{proforma.reference_proforma}{file_ext}"
            file_path = os.path.join(upload_dir, file_name)
            with open(file_path, 'wb+') as dest:
                for chunk in document_file.chunks():
                    dest.write(chunk)
            document_path = f"media/proformas/{file_name}"
            attachment = file_path

        # Envoi de l'email
        context = {
            'SUBJECT': sujet,
            'TEMPLATE': 'default_email.html',
            'EMAIL': email_dest,
            'message_contenu': body,
            'ATTACHMENT': attachment,
        }
        email_sent = send_email_auto(context)

        # Enregistrement
        notification = starlink_notification_client_proforma.objects.create(
            id_proforma_client=proforma,
            userid_id=data.get('userid'),
            sujet=sujet,
            body=body,
            document_path=document_path,
            email=email_dest,
            est_envoye=email_sent,
        )

        # Mise à jour est_notifier
        starlink_proforma_client.objects.filter(
            id_proforma_client=proforma.id_proforma_client
        ).update(est_notifier=1)

        return Response(
            StarinkNotificationClientProformaSerializer(notification).data,
            status=status.HTTP_201_CREATED
        )


class StarinkNotificationClientProformaListView(ListAPIView):
   
    serializer_class = StarinkNotificationClientProformaSerializer
    queryset = starlink_notification_client_proforma.objects.all().order_by('-date_envoi')
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = StarinkNotificationClientProformaFilter
    search_fields = ['sujet', 'email', 'body']
    ordering_fields = ['date_envoi', 'id_notification', 'id_proforma_client']

