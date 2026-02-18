import logging
from typing import Optional, Dict, Any
import requests

LOGGER = logging.getLogger(__name__)

DEFAULT_SMS_URL = "https://devapi.mediabox.bi/api_ussd_php/Smpp_econet/test_smpp_onamob"

def send_sms_notification(phone: str, txt_message: str, url: Optional[str] = None,
                          timeout: int = 10, extra_headers: Optional[Dict[str, str]] = None,
                          session: Optional[requests.Session] = None) -> Dict[str, Any]:
    """
    Envoie un SMS au endpoint SMPP.
    Payload JSON attendu: {"phone":"<numero>","txt_message":"<texte>"}
    Retourne: {"success": bool, "status_code": int|None, "response": str|None, "error": str|None}
    """
    url = url or DEFAULT_SMS_URL
    payload = {"phone": str(phone), "txt_message": str(txt_message)}
    headers = {"Content-Type": "application/json"}
    if extra_headers:
        headers.update(extra_headers)

    sess = session or requests.Session()
    try:
        resp = sess.post(url, json=payload, headers=headers, timeout=timeout)
        LOGGER.debug("send_sms_notification payload=%s url=%s status=%s", payload, url, resp.status_code)
        return {"success": resp.ok, "status_code": resp.status_code, "response": resp.text, "error": None}
    except requests.RequestException as exc:
        LOGGER.exception("Failed to send SMS notification")
        return {"success": False, "status_code": None, "response": None, "error": str(exc)}