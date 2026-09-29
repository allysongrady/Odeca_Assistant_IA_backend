import json
import logging
from datetime import datetime

import requests
from django.conf import settings
from django.utils import timezone


logger = logging.getLogger(__name__)


class EBMSError(Exception):
    """Raised when the OBR eBMS service cannot complete a request."""


class EBMSClient:
    ENDPOINTS = {
        "login": "login/",
        "get_invoice": "getInvoice/",
        "add_invoice": "addInvoice_confirm/",
        "check_tin": "checkTIN/",
        "cancel_invoice": "cancelInvoice/",
        "stock_movement": "AddStockMovement/",
    }

    def __init__(self):
        self.base_url = settings.EBMS_API_BASE_URL.rstrip("/") + "/"
        self.timeout = settings.EBMS_TIMEOUT
        self.verify_ssl = settings.EBMS_VERIFY_SSL
        self.username = settings.EBMS_USERNAME
        self.password = settings.EBMS_PASSWORD

    def _url(self, endpoint_key):
        endpoint = self.ENDPOINTS[endpoint_key]
        return f"{self.base_url}{endpoint}"

    def _post(self, endpoint_key, payload, headers=None):
        try:
            response = requests.post(
                self._url(endpoint_key),
                json=payload,
                headers=headers or {"Content-Type": "application/json"},
                timeout=self.timeout,
                verify=self.verify_ssl,
            )
        except requests.RequestException as exc:
            raise EBMSError(f"Erreur de connexion eBMS: {exc}") from exc

        response_data = self._response_data(response)
        if response.status_code not in (200, 201):
            raise EBMSError(
                f"Erreur eBMS HTTP {response.status_code}: {response_data}. "
                f"Payload envoye: {payload}"
            )

        return response_data

    @staticmethod
    def _response_data(response):
        content_type = response.headers.get("Content-Type", "").lower()
        if "application/json" in content_type:
            return response.json()
        if response.text:
            try:
                return json.loads(response.text)
            except ValueError:
                return response.text
        return None

    def login(self):
        if not self.username or not self.password:
            raise EBMSError("Identifiants eBMS manquants dans la configuration.")

        data = self._post(
            "login",
            {"username": self.username, "password": self.password},
        )
        token = (data or {}).get("result", {}).get("token")
        if not token:
            raise EBMSError(f"Token eBMS absent dans la reponse: {data}")
        return token

    def headers(self):
        token = self.login()
        return {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {token}",
        }

    def add_invoice_confirm(self, payload):
        return self._post("add_invoice", payload, headers=self.headers())

    def get_invoice(self, invoice_identifier):
        return self._post(
            "get_invoice",
            {"invoice_identifier": invoice_identifier},
            headers=self.headers(),
        )

    def check_tin(self, tin):
        return self._post("check_tin", {"tp_TIN": tin}, headers=self.headers())

    def cancel_invoice(self, invoice_identifier, motif):
        return self._post(
            "cancel_invoice",
            {"invoice_identifier": invoice_identifier, "cn_motif": motif},
            headers=self.headers(),
        )

    def add_stock_movement(self, payload):
        return self._post("stock_movement", payload, headers=self.headers())


def _generate_client_acronym(nom_client: str) -> str:
    """Génère un acronyme lisible basé sur le nom du client."""
    if not nom_client:
        return "MB"

    import re

    stopwords = {"de", "du", "des", "la", "le", "les", "et", "and", "of", "the"}
    mots = re.findall(r"[A-Za-zÀ-ÖØ-öø-ÿ]+", nom_client)
    mots_utiles = [m for m in mots if m.lower() not in stopwords]

    if not mots_utiles:
        mots_utiles = mots
    if not mots_utiles:
        return "MB"

    if len(mots_utiles) == 1:
        return mots_utiles[0][:3].upper()

    return "".join(m[0].upper() for m in mots_utiles)


def generate_invoice_number(facture_id, nom_client: str = "", prefix: str = "MB") -> str:
    """Formate le numéro au format lettre + 4 chiffres, ex. GHN-0008."""
    if facture_id is None:
        facture_id = 0

    acronym = _generate_client_acronym(nom_client)
    if len(acronym) > 4:
        acronym = acronym[:4].upper()

    if not acronym:
        acronym = prefix

    return f"{acronym}-{int(facture_id):04d}"


def build_invoice_identifier(facture, invoice_datetime=None):
    invoice_number = str(facture.num_facture or f"STAR-{facture.id}")
    configured_system_id = settings.EBMS_SYSTEM_IDENTIFICATION or "ws400063150901368"
    invoice_datetime = invoice_datetime or facture.date_insertion or datetime.now()
    if timezone.is_aware(invoice_datetime):
        invoice_datetime = timezone.localtime(invoice_datetime)
    date_value = invoice_datetime.strftime("%Y%m%d%H%M%S")
    return f"{settings.EBMS_TAXPAYER_TIN}/{configured_system_id}/{date_value}/{invoice_number}"

def validate_starlink_invoice_payload(payload):
    required_fields = (
        "invoice_number", "invoice_date", "invoice_type", "tp_type", "tp_name",
        "tp_TIN", "tp_trade_number", "tp_phone_number", "tp_address_commune",
        "tp_address_quartier", "vat_taxpayer", "ct_taxpayer", "tl_taxpayer",
        "tp_fiscal_center", "tp_activity_sector", "tp_legal_form", "payment_type",
        "customer_name", "invoice_identifier", "invoice_items",
    )
    missing = [field for field in required_fields if payload.get(field) in (None, "", [])]
    if missing:
        raise EBMSError(f"Champs obligatoires eBMS manquants: {', '.join(missing)}")

    length_limits = {
        "invoice_number": 30,
        "tp_name": 100,
        "tp_TIN": 15,
        "tp_trade_number": 30,
        "tp_postal_number": 20,
        "tp_phone_number": 20,
        "tp_address_province": 50,
        "tp_address_commune": 50,
        "tp_address_quartier": 50,
        "tp_address_avenue": 50,
        "tp_address_rue": 50,
        "tp_address_number": 10,
        "tp_fiscal_center": 20,
        "tp_activity_sector": 20,
        "tp_legal_form": 50,
        "customer_name": 100,
        "invoice_identifier": 90,
    }
    too_long = [
        f"{field} (max {limit})"
        for field, limit in length_limits.items()
        if payload.get(field) is not None and len(str(payload.get(field))) > limit
    ]
    if too_long:
        raise EBMSError(f"Champs eBMS trop longs: {', '.join(too_long)}")

    if str(payload.get("tp_type")) not in ("1", "2"):
        raise EBMSError("tp_type doit valoir '1' ou '2'.")
    for field in ("vat_taxpayer", "ct_taxpayer", "tl_taxpayer"):
        if str(payload.get(field)) not in ("0", "1"):
            raise EBMSError(f"{field} doit valoir '0' ou '1'.")
    if str(payload.get("payment_type")) not in ("1", "2", "3", "4"):
        raise EBMSError("payment_type doit être compris entre '1' et '4'.")

    required_item_fields = (
        "item_designation", "item_quantity", "item_price", "item_ct", "item_tl",
        "item_ott_tax", "item_tsce_tax", "item_price_nvat", "vat",
        "item_price_wvat", "item_total_amount",
    )
    for index, item in enumerate(payload["invoice_items"], start=1):
        item_missing = [field for field in required_item_fields if item.get(field) in (None, "")]
        if item_missing:
            raise EBMSError(
                f"Champs eBMS manquants sur la ligne {index}: {', '.join(item_missing)}"
            )
        if len(str(item["item_designation"])) > 500:
            raise EBMSError(f"item_designation dépasse 500 caractères sur la ligne {index}.")


def build_starlink_invoice_payload(
    facture,
    paiement=None,
    payload_override=None,
    cancelled_invoice_ref="",
):
    if payload_override:
        return payload_override

    client = facture.client_id
    amount = float(facture.montant or facture.montant_payer or 0)
    vat_rate = float(settings.EBMS_DEFAULT_VAT_RATE or 0)
    amount_nvat = round(amount / (1 + vat_rate), 2) if vat_rate else amount
    vat_amount = round(amount - amount_nvat, 2)
    invoice_datetime = facture.date_insertion or datetime.now()
    if timezone.is_aware(invoice_datetime):
        invoice_datetime = timezone.localtime(invoice_datetime)
    invoice_number = str(facture.num_facture or f"STAR-{facture.id}")

    item_designation = "Service Starlink"
    if paiement and paiement.type_abonnement_id:
        item_designation = paiement.type_abonnement_id.description or item_designation
    elif facture.abonnement_id and facture.abonnement_id.type_abonnement:
        item_designation = facture.abonnement_id.type_abonnement.description or item_designation

    customer_tin = getattr(client, "nif", "") if client else ""
    if str(customer_tin).strip().upper() in {"N/A", "NA", "NONE", "NULL"}:
        customer_tin = ""

    payload = {
        "invoice_number": invoice_number,
        "invoice_date": invoice_datetime.strftime("%Y-%m-%d %H:%M:%S"),
        "invoice_type": "FN",
        "tp_type": str(settings.EBMS_TAXPAYER_TYPE),
        "tp_name": settings.EBMS_TAXPAYER_NAME,
        "tp_TIN": settings.EBMS_TAXPAYER_TIN,
        "tp_address_province": settings.EBMS_TAXPAYER_PROVINCE,
        "tp_address_commune": settings.EBMS_TAXPAYER_COMMUNE,
        "tp_address_avenue": settings.EBMS_TAXPAYER_AVENUE,
        "tp_address_quartier": settings.EBMS_TAXPAYER_QUARTIER,
        "tp_address_rue": settings.EBMS_TAXPAYER_RUE,
        "tp_address_number": settings.EBMS_TAXPAYER_ADDRESS_NUMBER,
        "tp_trade_number": settings.EBMS_TAXPAYER_TRADE_NUMBER,
        "tp_postal_number": settings.EBMS_TAXPAYER_POSTAL_NUMBER,
        "tp_phone_number": settings.EBMS_TAXPAYER_PHONE,
        "tp_email": settings.EBMS_TAXPAYER_EMAIL,
        "vat_taxpayer": str(settings.EBMS_VAT_TAXPAYER),
        "ct_taxpayer": str(settings.EBMS_CT_TAXPAYER),
        "tl_taxpayer": str(settings.EBMS_TL_TAXPAYER),
        "tp_fiscal_center": settings.EBMS_TAXPAYER_FISCAL_CENTER,
        "tp_activity_sector": settings.EBMS_TAXPAYER_ACTIVITY_SECTOR,
        "tp_legal_form": settings.EBMS_TAXPAYER_LEGAL_FORM,
        "payment_type": str(settings.EBMS_DEFAULT_PAYMENT_TYPE),
        "invoice_currency": settings.EBMS_DEFAULT_CURRENCY,
        "customer_name": client.nom if client else "",
        "customer_TIN": customer_tin,
        "customer_address": client.adresse if client and client.adresse else "",
        "vat_customer_payer": str(settings.EBMS_DEFAULT_CUSTOMER_VAT_PAYER),
        "cancelled_invoice_ref": cancelled_invoice_ref,
        "invoice_ref": "",
        "cn_motif": "",
        "invoice_identifier": build_invoice_identifier(facture, invoice_datetime),
        "invoice_items": [
            {
                "item_designation": item_designation,
                "item_quantity": 1,
                "item_price": amount_nvat,
                "item_ct": "0",
                "item_tl": "0",
                "item_ott_tax": "0",
                "item_tsce_tax": "0",
                "item_price_nvat": amount_nvat,
                "vat": vat_amount,
                "item_price_wvat": amount,
                "item_total_amount": amount,
            }
        ],
    }
    validate_starlink_invoice_payload(payload)
    return payload


def send_starlink_invoice_to_ebms(
    facture,
    paiement=None,
    payload_override=None,
    cancelled_invoice_ref="",
):
    payload = build_starlink_invoice_payload(
        facture,
        paiement,
        payload_override,
        cancelled_invoice_ref,
    )
    validate_starlink_invoice_payload(payload)
    logger.info("Sending facture %s to eBMS", facture.id)
    client = EBMSClient()
    try:
        response = client.add_invoice_confirm(payload)
    except EBMSError as exc:
        # Une facture peut avoir ete acceptee par OBR avant une coupure reseau;
        # dans ce cas, le nouvel envoi renvoie 409 pour numero deja existant.
        if "HTTP 409" not in str(exc) or "même numéro existe déjà" not in str(exc):
            raise
        response = client.get_invoice(payload["invoice_identifier"])

    # L'OBR ne considere la facture recue qu'avec un accuse complet.
    result = response.get("result") if isinstance(response, dict) else None
    has_receipt = (
        isinstance(result, dict)
        and bool(result.get("invoice_registered_number"))
        and bool(result.get("invoice_registered_date"))
        and bool(response.get("electronic_signature"))
    )
    if not isinstance(response, dict) or response.get("success") is not True or not has_receipt:
        raise EBMSError(f"Accuse de reception eBMS invalide ou incomplet: {response}")

    invoice_identifier = payload.get("invoice_identifier")
    if invoice_identifier:
        facture.invoice_identifier = invoice_identifier
        facture.save(update_fields=["invoice_identifier"])

    return {"payload": payload, "response": response}


def build_stock_movement_payload(
    type_equipement,
    quantity,
    movement_type,
    description="",
    invoice_ref="",
    payload_override=None,
):
    if payload_override:
        return payload_override

    now = timezone.localtime() if settings.USE_TZ else datetime.now()
    item_code = type_equipement.code or f"EQUIP-{type_equipement.id}"
    system_or_device_id = settings.EBMS_SYSTEM_IDENTIFICATION or "ws400063150901368"

    return {
        "system_or_device_id": system_or_device_id,
        "item_code": item_code,
        "item_designation": type_equipement.description or item_code,
        "item_quantity": abs(float(quantity or 0)),
        "item_measurement_unit": settings.EBMS_STOCK_MEASUREMENT_UNIT,
        "item_cost_price": abs(float(settings.EBMS_STOCK_COST_PRICE or 0)),
        "item_cost_price_currency": settings.EBMS_DEFAULT_CURRENCY,
        "item_movement_type": movement_type,
        "item_movement_invoice_ref": invoice_ref or "",
        "item_movement_description": description or "",
        "item_movement_date": now.strftime("%Y-%m-%d %H:%M:%S"),
    }


def send_stock_movement_to_ebms(
    type_equipement,
    quantity,
    movement_type,
    description="",
    invoice_ref="",
    payload_override=None,
):
    payload = build_stock_movement_payload(
        type_equipement=type_equipement,
        quantity=quantity,
        movement_type=movement_type,
        description=description,
        invoice_ref=invoice_ref,
        payload_override=payload_override,
    )
    logger.info("Sending stock movement %s to eBMS", payload.get("item_code"))
    response = EBMSClient().add_stock_movement(payload)
    return {"payload": payload, "response": response}
