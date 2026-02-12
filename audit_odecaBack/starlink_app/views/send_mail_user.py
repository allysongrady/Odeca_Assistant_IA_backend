from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.conf import settings
from starlink_app.modules.starlink_client.models import StarlinkClient

class SendEmailView(APIView):

    def get(self, request):
        # Vérifier si on est en mode test
        test_mode = request.query_params.get("test", "false").lower() == "true"

        if test_mode:
            # Liste de clients en mode test
            clients = [
                {"nom": "raphael", "email": "mushota09@gmail.com"},
                {"nom": "martin", "email": "mushotaraphael09@gmail.com"}
            ]
        else:
            # Liste des clients depuis la base de données
            clients = list(StarlinkClient.objects.all().values("nom", "email"))

            if not clients:
                return Response(
                    {"error": "Aucun utilisateur trouvé."},
                    status=status.HTTP_404_NOT_FOUND
                )

        # Extraire les emails pour le BCC
        emails = [client["email"] for client in clients]

        # Contexte pour le template
        context = {"clients": clients}

        # Sujet et contenu HTML
        subject = "Informations de Connexion"
        html_content = render_to_string("email_template.html", context)

        # Création de l'email avec BCC
        email_message = EmailMultiAlternatives(
            subject,
            "",  # version texte vide
            settings.DEFAULT_FROM_EMAIL,
            [],
            bcc=emails
        )

        email_message.attach_alternative(html_content, "text/html")
        email_message.send()

        return Response(
            {
                "message": "Email envoyé avec succès.",
                "mode": "TEST" if test_mode else "PRODUCTION",
                "emails": emails
            },
            status=status.HTTP_200_OK
        )
