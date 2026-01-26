from rest_framework import viewsets
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django.db.models import Q
from .models import starlink_notification
from .serialisers import J_starlink_notificationSerializer, I_starlink_notificationSerializer
from .filter import starlink_notificationFilter

from other_modules.email_config import *

class starlink_notificationAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = starlink_notification.objects.all()
    serializer_class_read = J_starlink_notificationSerializer
    serializer_class_write = I_starlink_notificationSerializer
    filterset_class = starlink_notificationFilter
    search_fields = []
   
    permit_list_expands = [
        'id_user'
    ]




import io
# from reportlab.lib.pagesizes import A4
# from reportlab.pdfgen import canvas
from django.core.files.base import ContentFile
from datetime import datetime
from rest_framework.decorators import api_view

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status


# def generate_notification_pdf(message, email):
#     buffer = io.BytesIO()
#     p = canvas.Canvas(buffer, pagesize=A4)

#     width, height = A4
#     y = height - 50

#     p.setFont("Helvetica-Bold", 14)
#     p.drawString(50, y, "STARLINK - NOTIFICATION CLIENT")

#     y -= 40
#     p.setFont("Helvetica", 11)
#     p.drawString(50, y, f"Date : {datetime.now().strftime('%d/%m/%Y')}")

#     y -= 30
#     p.drawString(50, y, f"Email destinataire : {email}")

#     y -= 40
#     p.drawString(50, y, "Message :")

#     y -= 20
#     text = p.beginText(50, y)
#     text.setFont("Helvetica", 11)

#     for line in message.split("\n"):
#         text.textLine(line)

#     p.drawText(text)

#     p.showPage()
#     p.save()

#     buffer.seek(0)

#     filename = f"notification_{datetime.now().strftime('%d_%m_%Y_%H%M%S')}.pdf"
#     return ContentFile(buffer.read(), name=filename)



# @api_view(['GET'])
# def cron_job_notification_client(request):
#     try:
#         getAllEmail = ['marcellinlukindula@gmail.com','martin@mediabox.bi']
#         # getAllEmail = starlink_notification.objects.all().values('email')

#         message = request.data.get("message")
#         id_user = request.data.get("id_user")

#         for item_email in getAllEmail:

#             # 1️⃣ Génération du PDF
#             pdf_file = generate_notification_pdf(
#                 message=message,
#                 email=item_email
#             )

#             # 2️⃣ Envoi email
#             context = {
#                 "MESSAGE": message,
#                 "EMAIL": item_email,
#                 "TEMPLATE":"starlink_notification.html",
#                 "SUBJECT": "Notification Starlink",
#                 "ATTACHMENT": pdf_file,
#             }

#             send = send_email_auto(context)

#             # 3️⃣ Sauvegarde en base
#             if send:
#                 data = {
#                     "message": message,
#                     "email": item_email,
#                     "id_user": id_user,
#                     "document": pdf_file,
#                 }

#                 serializer = I_starlink_notificationSerializer(data=data)
#                 serializer.is_valid(raise_exception=True)
#                 serializer.save()

#         return Response(
#             {"status": "Notifications envoyées avec succès"},
#             status=status.HTTP_200_OK
#         )

#     except Exception as e:
#         return Response(
#             {"error": str(e)},
#             status=status.HTTP_500_INTERNAL_SERVER_ERROR
#         )
    
   