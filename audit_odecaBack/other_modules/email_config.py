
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

def send_email_auto_with_copie(context):
    """Envoie l'email avec pièce jointe (supporte fichier en mémoire et chemin disque)"""
    try:
        subject = context['SUBJECT']
        from_email = settings.EMAIL_HOST_USER
        html_message = render_to_string(context['TEMPLATE'], context)

        # Destinataires
        to_emails = [context['EMAIL']] if isinstance(context['EMAIL'], str) else context['EMAIL']
        
        # ✅ Gestion des CC (carbon copy)
        cc_emails = context.get('CC', [])
        if isinstance(cc_emails, str):
            cc_emails = [cc_emails]
        
        # ✅ Gestion des CCI (blind carbon copy)
        bcc_emails = context.get('BCC', [])
        if isinstance(bcc_emails, str):
            bcc_emails = [bcc_emails]

        message = EmailMultiAlternatives(
            subject=subject,
            body="",
            from_email=from_email,
            to=to_emails,
            cc=cc_emails,
            bcc=bcc_emails
        )
        message.attach_alternative(html_message, "text/html")

        # Gestion des pièces jointes
        attachment = context.get('ATTACHMENT')
        
        # if attachment:
        #     try:
        #         if isinstance(attachment, (list, tuple)):
        #             attachments = attachment
        #         else:
        #             attachments = [attachment]

        #         for att in attachments:
        #             if isinstance(att, str) and os.path.exists(att):
        #                 filename = os.path.basename(att)
        #                 with open(att, 'rb') as f:
        #                     message.attach(filename, f.read(), "application/pdf")

        #             elif hasattr(att, "read"):
        #                 if hasattr(att, "open"):
        #                     att.open("rb")
        #                 file_content = att.read()
        #                 filename = getattr(att, "name", "document.pdf")
        #                 message.attach(os.path.basename(filename), file_content, "application/pdf")
        #             else:
        #                 print(f"⚠️ Type d'attachement non supporté : {type(att)}")
        #     except Exception as e:
        #         print(f"❌ Erreur lors de l'attachement : {e}")

        attachment = context.get('ATTACHMENT')

        if attachment:
            try:
                attachments = attachment if isinstance(attachment, (list, tuple)) else [attachment]

                for att in attachments:

                    # Cas Django FileField / FieldFile
                    if hasattr(att, "path") and os.path.exists(att.path):
                        filename = os.path.basename(att.name)

                        with open(att.path, "rb") as f:
                            message.attach(
                                filename,
                                f.read(),
                                "application/pdf"
                            )

                    # Cas fichier uploadé en mémoire
                    elif hasattr(att, "read"):
                        if hasattr(att, "open"):
                            att.open("rb")

                        file_content = att.read()
                        filename = getattr(att, "name", "document.pdf")

                        message.attach(
                            os.path.basename(filename),
                            file_content,
                            "application/pdf"
                        )

                    # Cas chemin string
                    elif isinstance(att, str) and os.path.exists(att):
                        filename = os.path.basename(att)

                        with open(att, "rb") as f:
                            message.attach(
                                filename,
                                f.read(),
                                "application/pdf"
                            )

                    else:
                        print(f"⚠️ Type d'attachement non supporté : {type(att)}")

            except Exception as e:
                print(f"❌ Erreur lors de l'attachement : {e}")

        # Envoi
        message.send()
        
        # Log détaillé
        logger.info(f"Email envoyé à: {to_emails}")
        if cc_emails:
            logger.info(f"CC: {cc_emails}")
        if bcc_emails:
            logger.info(f"BCC: {bcc_emails}")
        
        return True

    except Exception as e:
        logger.error(f"Erreur lors de l'envoi de l'email: {e}")
        return False


# def send_email_auto(context):
#     """Envoie l'email avec pièce jointe (supporte fichier en mémoire et chemin disque)"""
#     try:
#         subject = context['SUBJECT']
#         from_email = settings.EMAIL_HOST_USER
#         html_message = render_to_string(context['TEMPLATE'], context)

#         message = EmailMultiAlternatives(subject, "", from_email, [context['EMAIL']])
#         message.attach_alternative(html_message, "text/html")

#         attachment = context.get('ATTACHMENT')

        
        
#         if attachment:
#             try:
#                 # 🔹 Si on reçoit une liste de fichiers, on boucle dessus
#                 if isinstance(attachment, (list, tuple)):
#                     attachments = attachment
#                 else:
#                     attachments = [attachment]

#                 for att in attachments:
#                     if isinstance(att, str) and os.path.exists(att):
#                         # ✅ Cas 1 : chemin de fichier
#                         filename = os.path.basename(att)
#                         with open(att, 'rb') as f:
#                             message.attach(filename, f.read(), "application/pdf")

#                     elif hasattr(att, "read"):
#                         # ✅ Cas 2 : fichier Django (FileField, ContentFile, etc.)
#                         if hasattr(att, "open"):
#                             att.open("rb")
#                         file_content = att.read()
#                         filename = getattr(att, "name", "document.pdf")
#                         message.attach(os.path.basename(filename), file_content, "application/pdf")

#                     else:
#                         print(f"⚠️ Type d’attachement non supporté : {type(att)}")

#             except Exception as e:
#                 print(f"❌ Erreur lors de l’attachement du fichier : {e}")


#         # Envoi de l'email
#         message.send()
#         logger.info(f"Email envoyé à: {context['EMAIL']}")
#         return True

#     except Exception as e:
#         logger.error(f"Erreur lors de l'envoi de l'email à {context.get('EMAIL')}: {e}")
#         return False



import mimetypes


def send_email_auto(context):
    """
    Envoie email HTML avec support :
    - pièce jointe chemin disque
    - Django File
    - liste d'attachements
    """

    try:

        subject = context['SUBJECT']
        from_email = settings.EMAIL_HOST_USER

        html_message = render_to_string(
            context['TEMPLATE'],
            context
        )

        # ✅ Gestion destinataires
        recipients = context.get('EMAIL')

        if isinstance(recipients, str):
            recipients = [recipients]

        # ✅ Création email
        message = EmailMultiAlternatives(
            subject,
            "",
            from_email,
            recipients
        )

        message.attach_alternative(
            html_message,
            "text/html"
        )

        # ✅ Pièces jointes
        attachment = context.get('ATTACHMENT')

        if attachment:

            try:

                attachments = (
                    attachment
                    if isinstance(attachment, (list, tuple))
                    else [attachment]
                )

                for att in attachments:

                    # ✅ Cas chemin physique disque
                    if isinstance(att, str) and os.path.exists(att):

                        filename = os.path.basename(att)

                        mime_type, _ = mimetypes.guess_type(att)

                        if not mime_type:
                            mime_type = "application/octet-stream"

                        with open(att, 'rb') as f:

                            message.attach(
                                filename,
                                f.read(),
                                mime_type
                            )

                    # ✅ Cas Django File
                    elif hasattr(att, "read"):

                        if hasattr(att, "open"):
                            att.open("rb")

                        file_content = att.read()

                        filename = getattr(
                            att,
                            "name",
                            "document"
                        )

                        mime_type, _ = mimetypes.guess_type(filename)

                        if not mime_type:
                            mime_type = "application/octet-stream"

                        message.attach(
                            os.path.basename(filename),
                            file_content,
                            mime_type
                        )

                    else:

                        print(
                            f"⚠️ Type attachment non supporté : {type(att)}"
                        )

            except Exception as e:

                print(f"❌ Erreur attachment : {e}")

                return False, str(e)

        # ✅ Envoi email
        result = message.send()

        logger.info(
            f"Email envoyé à: {recipients}"
        )

        return True, result

    except Exception as e:

        logger.error(
            f"Erreur email vers {context.get('EMAIL')}: {e}"
        )

        return False, str(e)
