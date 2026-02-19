"""
Authors: Franssen <franssen@mediabox.bi>
Description: SMS notification sender (returns Dict with details)
Date: 2026-02-16 (Updated 2026-02-18)
"""

import requests
import logging
import os
from typing import Dict, Any, Optional

LOGGER = logging.getLogger(__name__)

# Load SMS URL from env or use default
SMS_URL = os.getenv("SMS_API_URL", "https://prodev.mediabox.bi:22629/sms")


def send_sms_notification(phone: str, txt_message: str, timeout: int = 10) -> Dict[str, Any]:
    # Normalize phone: keep only digits
    digits_only = "".join(c for c in str(phone) if c.isdigit()).strip()
    
    # Remove +257 prefix if present, keep only local number (last 8 digits)
    if digits_only.startswith("257"):
        normalized_phone = digits_only[3:]  # Remove "257" prefix
    else:
        normalized_phone = digits_only

    payload = {
        "phone": normalized_phone,
        "txt_message": str(txt_message)
    }

    try:
        response = requests.post(
            SMS_URL,
            json=payload,
            timeout=timeout,
            verify=False  # For dev/prodev self-signed certificates
        )

        success = response.ok
        
        if success:
            LOGGER.info(f"SMS SENT SUCCESS | phone={normalized_phone} | status={response.status_code}")
        else:
            LOGGER.warning(
                f"SMS SEND FAILED | phone={normalized_phone} | status={response.status_code} | reason={response.reason}"
            )

        return {
            "success": success,
            "status_code": response.status_code,
            "response": response.text,
            "error": None if success else f"HTTP {response.status_code}: {response.reason}"
        }

    except requests.Timeout:
        LOGGER.error(f"SMS TIMEOUT | phone={normalized_phone} | timeout={timeout}s")
        return {
            "success": False,
            "status_code": None,
            "response": None,
            "error": f"Timeout after {timeout}s"
        }

    except requests.ConnectionError as exc:
        LOGGER.error(f"SMS CONNECTION_ERROR | phone={normalized_phone} | error={str(exc)[:100]}")
        return {
            "success": False,
            "status_code": None,
            "response": None,
            "error": f"Connection error: {str(exc)[:50]}"
        }

    except requests.RequestException as exc:
        LOGGER.exception(f"SMS REQUEST_EXCEPTION | phone={normalized_phone}")
        return {
            "success": False,
            "status_code": None,
            "response": None,
            "error": str(exc)[:100]
        }
