from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.response import Response
from rest_framework import status
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.conf import settings
from django.utils import timezone
import logging

from .models import StarlinkAncienClientSpidernetFrauduleux
from .serialisers import (
    J_StarlinkAncienClientSpidernetFrauduleuxSerializer,
    I_StarlinkAncienClientSpidernetFrauduleuxSerializer,
)
from .filters import StarlinkAncienClientSpidernetFrauduleuxFilter
from gestionUtilisateur.modules.admin_user.models import admin_user_new
from gestionUtilisateur.utils import DynamicExpandMixin
from cafe_app.utils import CustomPagination

logger = logging.getLogger(__name__)

NOTIFICATION_EMAIL = "jeanluckashindi812@gmail.com"


def _send_notification_email(instance):
    """Envoie un email de notification après insertion d'un client frauduleux."""
    try:
        enregistre_par = "—"
        if instance.user_id:
            try:
                user = admin_user_new.objects.get(admin_id=int(instance.user_id))
                enregistre_par = f"{user.nom} {user.prenom or ''}".strip()
            except (admin_user_new.DoesNotExist, ValueError, TypeError):
                enregistre_par = instance.user_id

        context = {
            "nom_client": instance.nom_client,
            "nif": instance.nif,
            "adresse": instance.adresse,
            "telephone_client": instance.telephone_client,
            "personne_contact": instance.personne_contact,
            "telephone_personne_contact": instance.telephone_personne_contact,
            "email_personne_contact": instance.email_personne_contact,
            "date_resiliation_fibre_optique": instance.date_resiliation_fibre_optique,
            "enregistre_par": enregistre_par,
            "date_enregistrement": timezone.now().strftime("%d/%m/%Y %H:%M"),
        }

        html_content = render_to_string(
            "ancien_client_spidernet_frauduleux_email.html", context
        )

        msg = EmailMultiAlternatives(
            subject="Information relative à l'utilisation potentiellement irrégulière de certains équipements Starlink",
            body="",
            from_email=settings.EMAIL_HOST_USER,
            to=[NOTIFICATION_EMAIL],
        )
        msg.attach_alternative(html_content, "text/html")
        msg.send()
        logger.info(f"Email de notification envoyé à {NOTIFICATION_EMAIL} pour client {instance.nom_client}")
    except Exception as e:
        logger.error(f"Erreur envoi email notification client frauduleux: {e}")


class StarlinkAncienClientSpidernetFrauduleuxAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkAncienClientSpidernetFrauduleux.objects.all().order_by('-date_enregistrement')
    serializer_class_read = J_StarlinkAncienClientSpidernetFrauduleuxSerializer
    serializer_class_write = I_StarlinkAncienClientSpidernetFrauduleuxSerializer
    filterset_class = StarlinkAncienClientSpidernetFrauduleuxFilter
    pagination_class = CustomPagination
    search_fields = [
        'nom_client',
        'nif',
        'adresse',
        'telephone_client',
        'personne_contact',
        'email_personne_contact',
    ]

    def get_serializer_class(self):
        if self.request.method in ('POST', 'PUT', 'PATCH'):
            return I_StarlinkAncienClientSpidernetFrauduleuxSerializer
        return J_StarlinkAncienClientSpidernetFrauduleuxSerializer

    def create(self, request, *args, **kwargs):
        serializer = I_StarlinkAncienClientSpidernetFrauduleuxSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        instance = serializer.save()
        _send_notification_email(instance)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
