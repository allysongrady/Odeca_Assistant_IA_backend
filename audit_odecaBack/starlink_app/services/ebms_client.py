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

    def cancel_invoice(self, invoice_signature, motif):
        return self._post(
            "cancel_invoice",
            {"invoice_signature": invoice_signature, "cn_motif": motif},
            headers=self.headers(),
        )

    def add_stock_movement(self, payload):
        return self._post("stock_movement", payload, headers=self.headers())


def build_invoice_identifier(facture):
    invoice_number = facture.num_facture or f"STAR-{facture.id}"
    configured_system_id = settings.EBMS_SYSTEM_IDENTIFICATION or "ws400063150901368"
    date_value = timezone.localtime().strftime("%Y%m%d%H%M%S")
    return f"{settings.EBMS_TAXPAYER_TIN}/{configured_system_id}/{date_value}/{invoice_number}"


def build_starlink_invoice_payload(facture, paiement=None, payload_override=None):
    if payload_override:
        return payload_override

    client = facture.client_id
    amount = float(facture.montant or facture.montant_payer or 0)
    paid_amount = float(facture.montant_payer or amount or 0)
    vat_rate = float(settings.EBMS_DEFAULT_VAT_RATE or 0)
    amount_nvat = round(amount / (1 + vat_rate), 2) if vat_rate else amount
    vat_amount = round(amount - amount_nvat, 2)
    now = timezone.localtime() if settings.USE_TZ else datetime.now()

    item_designation = "Service Starlink"
    if paiement and paiement.type_abonnement_id:
        item_designation = paiement.type_abonnement_id.description or item_designation
    elif facture.abonnement_id and facture.abonnement_id.type_abonnement:
        item_designation = facture.abonnement_id.type_abonnement.description or item_designation

    return {
        "invoice_number": facture.num_facture or f"STAR-{facture.id}",
        "invoice_date": now.strftime("%Y-%m-%d %H:%M:%S"),
        "invoice_type": "FN",
        "tp_type": settings.EBMS_TAXPAYER_TYPE,
        "tp_name": settings.EBMS_TAXPAYER_NAME,
        "tp_TIN": settings.EBMS_TAXPAYER_TIN,
        "tp_address_province": settings.EBMS_TAXPAYER_PROVINCE,
        "tp_address_commune": settings.EBMS_TAXPAYER_COMMUNE,
        "tp_address_avenue": settings.EBMS_TAXPAYER_AVENUE,
        "tp_address_quartier": settings.EBMS_TAXPAYER_QUARTIER,
        "tp_address_rue": settings.EBMS_TAXPAYER_RUE,
        "tp_address_number": settings.EBMS_TAXPAYER_ADDRESS_NUMBER,
        "tp_trade_number": settings.EBMS_TAXPAYER_TRADE_NUMBER,
        "tp_phone_number": settings.EBMS_TAXPAYER_PHONE,
        "tp_email": settings.EBMS_TAXPAYER_EMAIL,
        "vat_taxpayer": settings.EBMS_VAT_TAXPAYER,
        "ct_taxpayer": settings.EBMS_CT_TAXPAYER,
        "tl_taxpayer": settings.EBMS_TL_TAXPAYER,
        "tp_fiscal_center": settings.EBMS_TAXPAYER_FISCAL_CENTER,
        "tp_activity_sector": settings.EBMS_TAXPAYER_ACTIVITY_SECTOR,
        "tp_legal_form": settings.EBMS_TAXPAYER_LEGAL_FORM,
        "payment_type": settings.EBMS_DEFAULT_PAYMENT_TYPE,
        "invoice_currency": settings.EBMS_DEFAULT_CURRENCY,
        "customer_name": client.nom if client else "",
        "customer_TIN": client.nif if client and client.nif else "",
        "customer_address": client.adresse if client and client.adresse else "",
        "vat_customer_payer": 1 if client and client.nif else 0,
        "invoice_ref": "",
        "cn_motif": "",
        "invoice_identifier": build_invoice_identifier(facture),
        "invoice_items": [
            {
                "item_code": f"STAR-{facture.id}",
                "item_designation": item_designation,
                "item_quantity": 1,
                "item_price": paid_amount,
                "item_total_amount": paid_amount,
                "vat": vat_amount,
                "item_ct": "0",
                "item_tl": "0",
                "item_price_nvat": amount_nvat,
                "item_price_wvat": amount,
            }
        ],
    }


def send_starlink_invoice_to_ebms(facture, paiement=None, payload_override=None):
    payload = build_starlink_invoice_payload(facture, paiement, payload_override)
    logger.info("Sending facture %s to eBMS", facture.id)
    response = EBMSClient().add_invoice_confirm(payload)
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
