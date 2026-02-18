"""
Authors: Franssen <franssen@mediabox.bi>
Description: Simple SMS sender
Date: 2026-02-16
"""

import requests
import logging

LOGGER = logging.getLogger(__name__)

SMS_URL = "https://prodev.mediabox.bi:22629/sms"


def send_sms_notification(phone: str, txt_message: str) -> bool:
    """
    Envoie un SMS.
    Retourne True si succès, False sinon.
    """

    phone = "".join(c for c in str(phone) if c.isdigit() or c == "+").strip()

    payload = {
        "phone": phone,
        "txt_message": str(txt_message)
    }

    try:
        response = requests.post(
            SMS_URL,
            json=payload,
            timeout=10,
            verify=False
        )

        if response.ok:
            LOGGER.info(f"SMS envoyé avec succès à {phone}")
            return True
        else:
            LOGGER.warning(f"Echec SMS {phone} - Status: {response.status_code}")
            return False

    except Exception as e:
        LOGGER.error(f"Erreur envoi SMS {phone} - {str(e)}")
        return False
