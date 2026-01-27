
from django.template.loader import render_to_string
from django.core.mail import EmailMultiAlternatives

from django.core.mail import send_mail
from django.conf import settings  # Importer les settings
from django.contrib.auth import authenticate, get_user_model
from django.http import HttpResponse
from django.utils.html import strip_tags
from django.db import transaction
import logging
logger = logging.getLogger(__name__)
import os



def send_email_auto(context):
    """Envoie l'email avec pièce jointe (supporte fichier en mémoire et chemin disque)"""
    try:
        subject = context['SUBJECT']
        from_email = settings.EMAIL_HOST_USER
        html_message = render_to_string(context['TEMPLATE'], context)

        message = EmailMultiAlternatives(subject, "", from_email, [context['EMAIL']])
        message.attach_alternative(html_message, "text/html")

        attachment = context.get('ATTACHMENT')

        
        
        if attachment:
            try:
                # 🔹 Si on reçoit une liste de fichiers, on boucle dessus
                if isinstance(attachment, (list, tuple)):
                    attachments = attachment
                else:
                    attachments = [attachment]

                for att in attachments:
                    if isinstance(att, str) and os.path.exists(att):
                        # ✅ Cas 1 : chemin de fichier
                        filename = os.path.basename(att)
                        with open(att, 'rb') as f:
                            message.attach(filename, f.read(), "application/pdf")

                    elif hasattr(att, "read"):
                        # ✅ Cas 2 : fichier Django (FileField, ContentFile, etc.)
                        if hasattr(att, "open"):
                            att.open("rb")
                        file_content = att.read()
                        filename = getattr(att, "name", "document.pdf")
                        message.attach(os.path.basename(filename), file_content, "application/pdf")

                    else:
                        print(f"⚠️ Type d’attachement non supporté : {type(att)}")

            except Exception as e:
                print(f"❌ Erreur lors de l’attachement du fichier : {e}")


        # Envoi de l'email
        message.send()
        logger.info(f"Email envoyé à: {context['EMAIL']}")
        return True

    except Exception as e:
        logger.error(f"Erreur lors de l'envoi de l'email à {context.get('EMAIL')}: {e}")
        return False

