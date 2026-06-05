import random
import string

from django.conf import settings
from django.core.mail import send_mail


def generate_otp():
    """Generate a 6-digit OTP"""
    return ''.join(random.choices(string.digits, k=6))


def send_otp_email(email, otp, user_name=None):
    """Send OTP via email"""
    try:
        subject = 'Code de vérification - Réinitialisation mot de passe'
        greeting = f"Bonjour {user_name}," if user_name else "Bonjour,"

        html_message = f"""
        <!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN"
          "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd">
        <html xmlns="http://www.w3.org/1999/xhtml">
        <head>
            <meta http-equiv="Content-Type" content="text/html; charset=UTF-8" />
            <meta name="viewport" content="width=device-width, initial-scale=1.0" />
            <meta http-equiv="X-UA-Compatible" content="IE=edge" />
            <title>{subject}</title>
        </head>
        <body style="margin:0; padding:0; background-color:#f4f6f8; font-family:Arial, Helvetica, sans-serif;">
            <table width="100%" cellpadding="0" cellspacing="0" style="width:100%; background-color:#f4f6f8; padding:30px 0; border-spacing:0; border-collapse:collapse;">
                <tr>
                    <td align="center">
                        <table width="100%" cellpadding="0" cellspacing="0" style="max-width:600px; width:100%; background-color:#ffffff; border-radius:8px; overflow:hidden; box-shadow:0 2px 8px rgba(0,0,0,0.05); border-spacing:0; border-collapse:collapse;">

                            <tr>
                                <td>
                                    <img
                                        src="https://prodev.mediabox.bi:2802/public/upload/Images/bgnew.jpg"
                                        alt="Mediabox Starlink"
                                        style="width:100%; max-width:600px; height:auto; border:0; outline:none; text-decoration:none; display:block;"
                                    />
                                </td>
                            </tr>

                            <tr>
                                <td style="padding:35px 30px; color:#333333; font-size:14px; line-height:1.7;">
                                    <h1 style="margin:0 0 20px 0; color:#1a1a1a; font-size:22px; line-height:1.3; font-weight:bold;">
                                        Réinitialisation de votre compte Starlink
                                    </h1>

                                    <p style="margin:0 0 18px 0;">
                                        {greeting}
                                    </p>

                                    <p style="margin:0 0 18px 0;">
                                        Nous avons reçu une demande de réinitialisation du mot de passe de votre compte Starlink.
                                    </p>

                                    <p style="margin:0 0 18px 0;">
                                        Veuillez utiliser le code de vérification ci-dessous afin de poursuivre le processus de réinitialisation.
                                    </p>

                                    <table width="100%" cellpadding="0" cellspacing="0" style="border-spacing:0; border-collapse:collapse; margin:24px 0;">
                                        <tr>
                                            <td align="center" style="background-color:#f1f5ff; border:1px solid #dbe4ff; padding:22px; border-radius:8px;">
                                                <div style="color:#1a1a1a; font-size:14px; font-weight:bold; margin-bottom:12px;">
                                                    Code de vérification
                                                </div>
                                                <div style="display:inline-block; color:#000000; background-color:#ffffff; border:2px solid #dcdcdc; border-radius:8px; padding:14px 24px; font-size:32px; line-height:1; font-weight:bold; letter-spacing:8px;">
                                                    {otp}
                                                </div>
                                                <div style="color:#666666; font-size:13px; margin-top:14px;">
                                                    Ce code est valable pendant 15 minutes.
                                                </div>
                                            </td>
                                        </tr>
                                    </table>

                                    <div style="background-color:#fff3cd; border:1px solid #ffe69c; padding:15px; border-radius:6px; margin:24px 0;">
                                        <p style="margin:0; color:#856404; font-size:13px; line-height:1.5;">
                                            <strong>Conseil de sécurité :</strong>
                                            Ne partagez jamais ce code avec une autre personne, même si elle prétend travailler pour Mediabox ou Starlink.
                                        </p>
                                    </div>

                                    <p style="margin:0 0 18px 0;">
                                        Si vous n'êtes pas à l'origine de cette demande, vous pouvez simplement ignorer cet email.
                                        Aucun changement ne sera effectué sur votre compte.
                                    </p>

                                    <p style="margin:25px 0 0 0;">
                                        Cordialement,<br />
                                        <strong>
                                            Mediabox<br />
                                            Service Starlink
                                        </strong>
                                    </p>
                                </td>
                            </tr>

                            <tr>
                                <td style="background-color:#f8f9fa; text-align:center; font-size:11px; color:#777777; padding:15px;">
                                    © 2026 MediaBox - Tous droits réservés
                                </td>
                            </tr>

                        </table>
                    </td>
                </tr>
            </table>
        </body>
        </html>
        """

        plain_message = f"""
        Réinitialisation de votre compte Starlink

        {greeting}

        Nous avons reçu une demande de réinitialisation du mot de passe de votre compte Starlink.
        Voici votre code de vérification:

        {otp}

        Ce code expire dans 15 minutes.

        Si vous n'avez pas demandé cette réinitialisation, veuillez ignorer cet email.

        Cordialement,
        Mediabox - Service Starlink
        """

        send_mail(
            subject=subject,
            message=plain_message,
            html_message=html_message,
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[email],
            fail_silently=False,
        )

        return True

    except Exception:
        return False
