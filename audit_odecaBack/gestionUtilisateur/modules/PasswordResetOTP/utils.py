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

        html_message = f"""
        <html>
        <body style="font-family: Arial, sans-serif; margin: 0; padding: 20px; background-color: #f5f5f5;">

            <div style="max-width: 600px; margin: 0 auto; background-color: #ffffff; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1);">

                <div style="text-align: center; margin-bottom: 30px;">
                    <h1 style="color: #1a1a1a; margin-bottom: 10px;">
                        Réinitialisation de votre compte Starlink
                    </h1>

                    <p style="color: #666666; font-size: 16px;">
                        Mediabox Burundi
                    </p>
                </div>

                <div style="background-color: #f8f9fa; padding: 25px; border-radius: 8px; margin: 20px 0; text-align: center;">

                    <h2 style="color: #1a1a1a; margin-bottom: 15px;">
                        Code de vérification
                    </h2>

                    <div style="
                        display: inline-block;
                        font-size: 32px;
                        font-weight: bold;
                        color: #000000;
                        letter-spacing: 8px;
                        background-color: #ffffff;
                        padding: 15px 25px;
                        border-radius: 8px;
                        border: 2px solid #dcdcdc;
                    ">
                        {otp}
                    </div>

                    <p style="color: #666666; font-size: 14px; margin-top: 15px;">
                        Ce code est valable pendant 15 minutes.
                    </p>
                </div>

                <div style="margin-top: 30px; color: #333333; font-size: 16px; line-height: 1.7;">

                    <p>
                        {"Bonjour " + user_name + "," if user_name else "Bonjour,"}
                    </p>

                    <p>
                        Nous avons reçu une demande de réinitialisation du mot de passe de votre compte Starlink.
                    </p>

                    <p>
                        Veuillez utiliser le code de vérification ci-dessus afin de poursuivre le processus de réinitialisation.
                    </p>

                    <p>
                        Si vous n'êtes pas à l'origine de cette demande, vous pouvez simplement ignorer cet email.
                        Aucun changement ne sera effectué sur votre compte.
                    </p>

                </div>

                <div style="
                    background-color: #fff3cd;
                    border: 1px solid #ffe69c;
                    padding: 15px;
                    border-radius: 6px;
                    margin-top: 30px;
                ">

                    <p style="margin: 0; color: #856404; font-size: 14px; line-height: 1.5;">
                        <strong>Conseil de sécurité :</strong>
                        Ne partagez jamais ce code avec une autre personne,
                        même si elle prétend travailler pour Mediabox ou Starlink.
                    </p>

                </div>

                <div style="
                    text-align: center;
                    margin-top: 35px;
                    padding-top: 20px;
                    border-top: 1px solid #eeeeee;
                ">

                    <p style="color: #999999; font-size: 12px; margin-bottom: 5px;">
                        Cet email a été envoyé automatiquement.
                        Merci de ne pas y répondre.
                    </p>

                    <p style="color: #999999; font-size: 12px;">
                        © 2026 Mediabox Burundi - Tous droits réservés.
                    </p>

                </div>

            </div>

        </body>
        </html>
        """

        plain_message = f"""
        Réinitialisation de votre compte Starlink

        {"Bonjour " + user_name + "," if user_name else "Bonjour,"}

        Nous avons reçu une demande de réinitialisation du mot de passe de votre compte Starlink.
        Voici votre code de vérification:

        {otp}

        Ce code expire dans 15 minutes.

        Si vous n'avez pas demandé cette réinitialisation, veuillez ignorer cet email.

        Cordialement,
        Mediabox Burundi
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
