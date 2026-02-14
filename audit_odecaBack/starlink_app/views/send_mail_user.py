from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.conf import settings
from starlink_app.modules.starlink_client.models import StarlinkClient


class SendEmailView(APIView):

    def get(self, request):
        test_mode = request.query_params.get("test", "false").lower() == "true"

        if test_mode:
            clients = [
                {"nom": "rapha", "email": "mushota09@gmail.com"},
                {"nom": "Martin", "email": "martin@mediabox.bi"},
                # {"nom": "Ecole belge", "email": "chef.etablissement@ecolebelgeburundi.org"}
            ]
        else:
            clients = list(
                StarlinkClient.objects.all().values("nom", "email")
            )

            if not clients:
                return Response(
                    {"error": "Aucun utilisateur trouvé."},
                    status=status.HTTP_404_NOT_FOUND
                )

        subject = "Vos identifiants d’accès à votre espace personnel"

        for client in clients:
            context = {
                "nom": client["nom"],
                "email": client["email"],
                "password": "12345"  # à remplacer par un vrai password
            }

            html_content = render_to_string("email_template.html", context)

            email_message = EmailMultiAlternatives(
                subject,
                "",
                settings.EMAIL_HOST_USER,
                [client["email"]]  # IMPORTANT : email individuel
            )

            email_message.attach_alternative(html_content, "text/html")
            email_message.send()

        return Response(
            {
                "message": "Emails envoyés individuellement avec succès.",
                "mode": "TEST" if test_mode else "PRODUCTION"
            },
            status=status.HTTP_200_OK
        )
