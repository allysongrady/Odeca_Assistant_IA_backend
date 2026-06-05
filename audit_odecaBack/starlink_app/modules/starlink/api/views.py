import traceback

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from other_modules.email_config import *

from ..starlink_sdk.client import StarlinkClient
from .telemetry import aggregate_router_metrics

from collections import Counter


from .services import (
    get_account_info,
    get_data_usage,
    list_products,
    list_addresses,
    list_contacts,
    list_managed_customers,
    list_routers,
    get_router_config,
    list_service_lines,
    get_service_line,
    list_user_terminals,
    stream_telemetry,
    get_data_usage_new
)


@api_view(['GET'])
def account_info_view(request):
    data = get_account_info()
    return Response(data, status=status.HTTP_200_OK)


@api_view(['GET'])
def data_usage_view(request):
    previous = int(request.GET.get("previous", 1))
    page = int(request.GET.get("page", 0))
    limit = int(request.GET.get("limit", 50))


    data = get_data_usage(previous, page, limit)

    return Response(data)


#=========================================================================
#=========================================================================
#=========================================================================
from ..starlink_sdk.client import StarlinkClient
from ..starlink_sdk.endpoints import data_usage

def query_data_usage(
    client: StarlinkClient,
    page: int,
    limit: int,
    service_line_numbers: list = None,
    accountNumber: list = None,
    previous_billing_cycles: int = 1,
    active_only: bool = True,
) -> dict:
    """
    Requête pour obtenir les données d'utilisation
    """
    payload = {
        "serviceLineNumbers": service_line_numbers if service_line_numbers else [],
        "accountNumber": accountNumber if accountNumber else [],
        "previousBillingCycles": previous_billing_cycles,
        "activeServiceLinesOnly": active_only,
    }

    # Nettoyer le payload (enlever les clés None)
    payload = {k: v for k, v in payload.items() if v is not None}

    path = f"/public/v2/data-usage/query?page={page}&limit={limit}"
    return client.post(path, json=payload)

def get_data_usage_new(previous: int, page: int, limit: int, sl: str = None, acc: str = None) -> dict:
    """
    Récupère les données d'utilisation avec filtres optionnels
    """
    client = StarlinkClient()

    # Convertir sl en liste si fourni
    service_line_numbers = [sl] if sl else []
    accountNumber = [acc] if acc else []

    return query_data_usage(
        client,
        page=page,
        limit=limit,
        previous_billing_cycles=previous,
        service_line_numbers=service_line_numbers,
        accountNumber=accountNumber,
        active_only=True,
    )

@api_view(['GET'])
def data_usage_view_get_new(request):
    """
    Vue API pour récupérer les données d'utilisation
    """
    # Récupérer les paramètres de la requête
    service_line_numbers = request.query_params.get("sl", None)
    accountNumber = request.query_params.get("acc", None)
    previous = int(request.query_params.get("previous", 1))
    page = int(request.query_params.get("page", 0))
    limit = int(request.query_params.get("limit", 100))


    # Récupérer les données
    data = get_data_usage_new(previous, page, limit, service_line_numbers, accountNumber)

    return Response(data)
#====================================================================
#====================================================================
#====================================================================

@api_view(['GET'])
def products_view(request):
    page = int(request.GET.get("page", 0))
    limit = int(request.GET.get("limit", 50))

    data = list_products(page, limit)
    return Response(data)


@api_view(['GET'])
def addresses_view(request):
    data = list_addresses()
    return Response(data)


@api_view(['GET'])
def contacts_view(request):
    data = list_contacts()
    return Response(data)


@api_view(['GET'])
def managed_customers_view(request):
    data = list_managed_customers()
    return Response(data)


@api_view(['GET'])
def routers_view(request):
    data = list_routers()
    return Response(data)


@api_view(['GET'])
def router_config_view(request, config_id):
    data = get_router_config(config_id)
    return Response(data)


@api_view(['GET'])
def service_lines_view(request):
    page= request.query_params.get("page", 0)
    limit = request.query_params.get("limit", 100)
    data = list_service_lines(page=page, limit=limit)
    return Response(data)


@api_view(['GET'])
def service_line_detail_view(request, sl_number):
    data = get_service_line(sl_number)
    return Response(data)


@api_view(['GET'])
def user_terminals_view(request):
    page = int(request.GET.get("page", 0))
    limit = int(request.GET.get("limit", 50))
    sl = request.GET.get("sl")
    status_filter = request.GET.get("status")
    ut = request.GET.get("ut")

    data = list_user_terminals(page, limit, sl, status_filter, ut)
    return Response(data)


@api_view(['GET'])
def telemetry_view(request):
    batch_size = int(request.data.get("batch_size", 100))
    cursor = request.data.get("cursor")

    data = stream_telemetry(batch_size, cursor)
    return Response(data)

#=========================================

from .telemetry import (
    stream_once,
    collect_batches,
)


@api_view(['GET'])
def telemetry_stream_view(request):
    batch_size = int(request.data.get("batch_size", 50))
    cursor = request.data.get("cursor")

    data = stream_once(batch_size=batch_size, cursor=cursor)
    return Response(data, status=status.HTTP_200_OK)

#============================================================
import h3
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

# ============================================================================
# CONFIGURATION
# ============================================================================

H3_CELL_ID_INDEX = 10

ROUTER_COLUMNS = [
    "DeviceType", "UtcTimestampNs", "DeviceId", "WifiUptimeS", "WifiSoftwareVersion",
    "WifiHardwareVersion", "WifiIsRepeater", "WifiHopsFromController", "WifiIsBypassed",
    "InternetPingDropRate", "InternetPingLatencyMs", "WifiPopPingDropRate", "WifiPopPingLatencyMs",
    "DishPingDropRate", "DishPingLatencyMs", "Clients", "Clients2Ghz", "Clients5Ghz", "ClientsEth",
    "WanRxBytes", "WanTxBytes", "Clients2GhzRxRateMbpsMin", "Clients2GhzRxRateMbpsMax",
    "Clients2GhzRxRateMbpsAvg", "Clients2GhzTxRateMbpsMin", "Clients2GhzTxRateMbpsMax",
    "Clients2GhzTxRateMbpsAvg", "Clients5GhzRxRateMbpsMin", "Clients5GhzRxRateMbpsMax",
    "Clients5GhzRxRateMbpsAvg", "Clients5GhzTxRateMbpsMin", "Clients5GhzTxRateMbpsMax",
    "Clients5GhzTxRateMbpsAvg", "Clients2GhzSignalStrengthMin", "Clients2GhzSignalStrengthMax",
    "Clients2GhzSignalStrengthAvg", "Clients5GhzSignalStrengthMin", "Clients5GhzSignalStrengthMax",
    "Clients5GhzSignalStrengthAvg", "DishId", "ActiveAlerts"
]

USER_TERMINAL_COLUMNS = [
    "DeviceType", "UtcTimestampNs", "DeviceId", "PopPingDropRate", "PopPingLatency",
    "Unknown5", "DownlinkThroughput", "UplinkThroughput", "HardwareVersion", "SignalQuality",
    "H3CellId", "State", "SoftwareVersion", "Alerts"
]


# ============================================================================
# CONVERSION H3 - CORRECTION POUR V4.4.2
# ============================================================================

def h3_to_coords(cell_id, debug=False):
    """
    Convertit H3 Cell ID (int) en lat/lng.
    CORRECTION: Utilise string hex pour h3-py v4 (bug avec int).
    """
    if not isinstance(cell_id, int) or cell_id <= 0:
        return None, None

    try:
        # === FIX POUR H3-PY V4 ===
        # h3-py v4.4.2 a un bug: cell_to_latlng(int) échoue avec
        # "int() can't convert non-string with explicit base"
        # Solution: passer la string hex sans '0x'
        if hasattr(h3, 'cell_to_latlng'):
            try:
                hex_str = format(cell_id, 'x')  # '856ad867fffffff' au lieu de 0x...
                coords = h3.cell_to_latlng(hex_str)
                return float(coords[0]), float(coords[1])
            except Exception as e:
                if debug:
                    print(f"   v4 hex error: {e}")
                # Fallback: essayer avec int quand même (pour versions corrigées)
                try:
                    coords = h3.cell_to_latlng(cell_id)
                    return float(coords[0]), float(coords[1])
                except:
                    pass

        # === FALLBACK H3-PY V3 ===
        if hasattr(h3, 'h3_to_geo'):
            try:
                # v3 fonctionne avec les ints
                coords = h3.h3_to_geo(cell_id)
                return float(coords[0]), float(coords[1])
            except Exception as e:
                if debug:
                    print(f"   v3 error: {e}")

        # === DERNIER RECOURS: String avec 0x ===
        if hasattr(h3, 'cell_to_latlng'):
            try:
                coords = h3.cell_to_latlng(hex(cell_id))
                return float(coords[0]), float(coords[1])
            except:
                pass

    except Exception as e:
        if debug:
            print(f"   Unexpected error: {e}")

    return None, None


# ============================================================================
# PARSING
# ============================================================================

def parse_router_event(event):
    """Parse un événement routeur."""
    if len(event) < len(ROUTER_COLUMNS):
        event = event + [None] * (len(ROUTER_COLUMNS) - len(event))

    d = dict(zip(ROUTER_COLUMNS, event))
    d["lat"] = None
    d["lng"] = None
    return d


def parse_user_terminal_event(event, debug=False):
    """Parse un événement user terminal."""
    if len(event) < len(USER_TERMINAL_COLUMNS):
        event = event + [None] * (len(USER_TERMINAL_COLUMNS) - len(event))

    d = dict(zip(USER_TERMINAL_COLUMNS, event))
    device_id = d.get("DeviceId", "unknown")

    # Récupération H3CellId à l'index 10
    h3_cell_id = event[H3_CELL_ID_INDEX] if len(event) > H3_CELL_ID_INDEX else None

    if debug:
        print(f"\n🔍 {device_id}")
        print(f"   H3CellId: {h3_cell_id}")
        if isinstance(h3_cell_id, int):
            print(f"   Hex: {format(h3_cell_id, 'x')}")

    # Conversion
    lat, lng = None, None
    if isinstance(h3_cell_id, int):
        lat, lng = h3_to_coords(h3_cell_id, debug=debug)

        if debug:
            if lat:
                print(f"   ✅ Coords: {lat:.6f}, {lng:.6f}")
            else:
                print(f"   ❌ Conversion failed")

    d["lat"] = lat
    d["lng"] = lng

    return d


def associate_router_locations(metrics):
    """Associe les routeurs aux user terminals."""
    # Map: DeviceId -> coords
    terminal_locs = {}
    for m in metrics:
        if m.get("DeviceType") == "u" and m.get("lat") is not None:
            terminal_locs[m["DeviceId"]] = (m["lat"], m["lng"])

    # Association
    for m in metrics:
        if m.get("DeviceType") == "r":
            dish_id = m.get("DishId")
            if dish_id and dish_id in terminal_locs:
                lat, lng = terminal_locs[dish_id]
                m["lat"] = lat
                m["lng"] = lng

    return metrics


# ============================================================================
# VUE API
# ============================================================================

@api_view(['GET'])
def telemetry_metrics_view(request):
    """
    Endpoint Starlink Telemetry - Corrigé pour h3-py v4.4.2
    """
    batch_size = int(request.GET.get("batch_size", 50))
    cursor = request.GET.get("cursor")
    debug = request.GET.get("debug", "false").lower() == "true"

    try:
        raw_data = stream_telemetry(batch_size=batch_size, cursor=cursor)
        events = raw_data.get("data", {}).get("values", [])

        if not events:
            return Response({"count": 0, "cursor": None, "results": []})

        metrics = []

        for event in events:
            if not event:
                continue

            device_type = event[0]

            if device_type == "u":
                metrics.append(parse_user_terminal_event(event, debug=debug))
            elif device_type == "r":
                metrics.append(parse_router_event(event))

        # Association
        metrics = associate_router_locations(metrics)

        # Stats
        terminals = [m for m in metrics if m.get("DeviceType") == "u"]
        routers = [m for m in metrics if m.get("DeviceType") == "r"]

        return Response({
            "count": len(metrics),
            "cursor": raw_data.get("data", {}).get("nextCursor"),
            "stats": {
                "total": len(metrics),
                "terminals": len(terminals),
                "routers": len(routers),
                "terminals_with_coords": sum(1 for t in terminals if t.get("lat") is not None),
                "routers_with_coords": sum(1 for r in routers if r.get("lat") is not None)
            },
            "results": metrics
        }, status=status.HTTP_200_OK)

    except Exception as e:
        import traceback
        return Response(
            {"error": str(e), "traceback": traceback.format_exc()},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
#============================================================

@api_view(['GET'])
def telemetry_collect_view(request):
    batch_size = int(request.data.get("batch_size", 50))
    sleep_s = float(request.data.get("sleep_s", 2.0))
    max_batches = int(request.data.get("max_batches", 1))
    out_dir = request.data.get("out_dir", "telemetry_out")

    result = collect_batches(
        out_dir=out_dir,
        batch_size=batch_size,
        sleep_s=sleep_s,
        max_batches=max_batches,
    )

    return Response(result, status=status.HTTP_200_OK)

#==========================================================================

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
import requests
from django.db import connection



from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
import requests
from starlink_app.modules.starlink_client_kit_abonnement.models import StarlinkClientKitAbonnement  # Import du modèle correct




# @api_view(['GET'])
# def insert_service_line_to_client_kit_abonnement(request):
#     base_url = "https://apps.mediabox.bi:8030/starlink/service-lines/"

#     inserted_count = 0
#     skipped_count = 0
#     errors = []

#     try:
#         # Appel unique avec un grand limit
#         # url = f"{base_url}?limit=500"  # Ajuste à plus si nécessaire
#         url = f"{base_url}"  # Ajuste à plus si nécessaire
#         response = requests.get(url, timeout=(10, 120))
#         response.raise_for_status()
#         data = response.json()

#         content = data.get('content', {})
#         results = content.get('results', [])
#         total_api = content.get('totalCount', 0)

#         for item in results:
#             service_line = item.get('serviceLineNumber', '').strip()
#             site = item.get('nickname', '').strip()

#             if not service_line:
#                 errors.append("serviceLineNumber manquant")
#                 continue

#             # Vérification des doublons (ignore majuscules/minuscules)
#             dataAl=StarlinkClientKitAbonnement.objects.filter(service_line__iexact=service_line)
#             if dataAl.exists():
#                 skipped_count += 1
#                 st=1 if item.get('active') else 0
#                 dataAl.update(statut=st)


#             else:
#                 StarlinkClientKitAbonnement.objects.create(
#                     service_line=service_line,
#                     site=site,
#                     statut=item.get('active')  # Actif par défaut si la clé est absente
#                 )
#                 inserted_count += 1

#         return Response({
#             'status': 'success',
#             'total_api': total_api,
#             'inserted': inserted_count,
#             'skipped': skipped_count,
#             'message': 'Synchronisation complète terminée',
#             'errors': errors
#         })

#     except Exception as e:
#         return Response({
#             'status': 'error',
#             'message': str(e)
#         }, status=500)
@api_view(['GET'])
def insert_service_line_to_client_kit_abonnement(request):

    base_url = "https://apps.mediabox.bi:8030/starlink/service-lines/"

    inserted_count = 0
    skipped_count = 0
    updated_count = 0
    errors = []

    try:
        page = 0   # ✅ défini AVANT la boucle
        limit = 100
        total_api = 0

        while True:

            url = f"{base_url}?page={page}&limit={limit}"
            response = requests.get(url, timeout=(10, 120))
            response.raise_for_status()
            data = response.json()

            content = data.get('content', {})
            results = content.get('results', [])
            total_api = content.get('totalCount', total_api)

            if not results:
                break  # ✅ on sort quand il n'y a plus de données

            for item in results:

                service_line = (item.get('serviceLineNumber') or "").strip()
                site = (item.get('nickname') or "").strip()
                is_active = item.get('active', False)

                if not service_line:
                    errors.append("serviceLineNumber manquant")
                    continue

                new_statut = 1 if is_active else 0

                existing = StarlinkClientKitAbonnement.objects.filter(
                    service_line__iexact=service_line
                ).first()

                if existing:
                    skipped_count += 1

                    if existing.statut != new_statut:
                        existing.statut = new_statut
                        existing.site = site
                        existing.save(update_fields=['statut','site'])
                        updated_count += 1
                else:
                    StarlinkClientKitAbonnement.objects.create(
                        service_line=service_line,
                        site=site,
                        statut=new_statut
                    )
                    inserted_count += 1

            page += 1  # ✅ on incrémente ici

        return Response({
            'status': 'success',
            'total_api': total_api,
            'inserted': inserted_count,
            'skipped': skipped_count,
            'updated': updated_count,
            'pages_processed': page,
            'message': 'Synchronisation complète terminée',
            'errors': errors
        })

    except Exception as e:
        return Response({
            'status': 'error',
            'message': str(e),
            'traceback': traceback.format_exc()
        }, status=500)


#=======================================================================================================================
#=======================================================================================================================
from django.utils import timezone
from datetime import timedelta
from django.core.mail import send_mail
from rest_framework.decorators import api_view
from rest_framework.response import Response
import requests

from starlink_app.modules.starlink_notification_consommation.models import starlink_notification_consommation

# @api_view(['GET'])
# def starlink_notification_abonnement_cron(request):
#     try:
#         # Récupérer les abonnements actifs
#         abonnements = StarlinkClientKitAbonnement.objects.filter(statut=1).order_by('-id')  # Trier par ID pour un ordre prévisible
        
#         notifications_envoyees = []
#         current_cycle_data = []
        
#         erreurs = []
        
#         for abonnement in abonnements:
#             try:
#                 service_line = abonnement.service_line
#                 site = abonnement.site
#                 code_client = abonnement.code_client
#                 client = abonnement.client_id
#                 clientEmail = abonnement.client_id.email if abonnement.client_id else None

#                 personne_contact = (
#                     client.personne_contact or client.nom
#                 ) if client else None
                
#                 nom_condition = (
#                     client.nom
#                     if not client.personne_contact
#                     else f"{client.personne_contact}-{client.nom}"
#                 )
                
#                 # CORRECTION: URL sans espace
#                 base_url = f"https://apps.mediabox.bi:8030/starlink/usage/?sl={service_line}"
                
#                 response = requests.get(base_url, timeout=30)
                
#                 if response.status_code != 200:
#                     erreurs.append({
#                         'service_line': service_line,
#                         'error': f'HTTP {response.status_code}'
#                     })
#                     continue
                
#                 data = response.json()
                
#                 # Vérifier si la réponse contient des résultats
#                 content = data.get('content', {})
#                 results = content.get('results', [])
                
#                 if not results:
#                     erreurs.append({
#                         'service_line': service_line,
#                         'error': 'Aucune donnée de consommation trouvée'
#                     })
#                     continue
                
#                 # Prendre le premier résultat (service line)
#                 service_data = results[0]
                
#                 # Récupérer le plan de service et la limite
#                 service_plan = service_data.get('servicePlan', {})
                
#                 # Récupérer les cycles de facturation (prendre le plus récent)
#                 billing_cycles = service_data.get('billingCycles', [])
#                 if not billing_cycles:
#                     erreurs.append({
#                         'service_line': service_line,
#                         'error': 'Aucun cycle de facturation trouvé'
#                     })
#                     continue
                
#                 # Prendre le cycle en cours (dernier de la liste)
#                 current_cycle = billing_cycles[-1]
                
#                 # Calculer la consommation totale du cycle actuel
    
#                 data_pool_usage = service_plan.get('dataPoolUsage', {})
#                 data_blocks = data_pool_usage.get('dataBlocks', [])

#                 # Vérifier si la liste n'est pas vide
#                 if data_blocks:
#                     data_block = data_blocks[0]  # premier bloc

#                     totalAmountGB = data_block.get('totalAmountGB', 0)
#                     consumedAmountGB = data_block.get('consumedAmountGB', 0)
#                     startDateUtc = data_block.get('startDateUtc', None)
#                     expirationDateUtc = data_block.get('expirationDateUtc', None)
#                 else:
#                     totalAmountGB = 0
#                     consumedAmountGB = 0
#                     startDateUtc = None
#                     expirationDateUtc = None
               
                
#                 # Consommation totale (priority + standard + opt-in)
#                 # total_consumed_gb = total_priority_gb + total_standard_gb + total_opt_in_gb
#                 total_consumed_gb = consumedAmountGB
                

#                 # Calculer le pourcentage
#                 percentage = (total_consumed_gb / totalAmountGB * 100) if totalAmountGB > 0 else 0
                
#                 current_cycle_data.append({
#                     'service_line': service_line,
#                     'total_consumed_gb': total_consumed_gb,
#                     'totalAmountGB': totalAmountGB,
#                     'percentage': f"{round(percentage, 1)} %",
#                     'startDateUtc': startDateUtc,
#                     'expirationDateUtc': expirationDateUtc
#                 })
                
#                 # Déterminer le type de notification
#                 notification_type = None
#                 if percentage >= 100:
#                     notification_type = 'CRITICAL'
#                 elif percentage >= 70 and percentage < 100:
#                     notification_type = 'WARNING'
#                 else:
#                     continue  # Pas de notification nécessaire
                
#                 # Vérifier si notification déjà envoyée récemment (24h)
#                 derniere_notification = starlink_notification_consommation.objects.filter(
#                     service_line=service_line,
#                     type=notification_type,
#                     client_id=client.id
#                 ).first()
                
#                 if not derniere_notification:
#                     # Préparer le message selon le type
#                     if notification_type == 'WARNING':
#                         template="starlink_notification_consommation_80.html"
#                         subject=f"Alerte – Utilisation à 70 % de votre abonnement Starlink"
                        
#                     else:  # CRITICAL
#                         template="starlink_notification_consommation_100.html"
#                         subject=f"Action requise – Abonnement Starlink arrivé à 100 %"
                        
#                     # getAllEmail = ['christa@mediabox.bi','bimotiva1@gmail.com','alexis@mediabox.bi']
#                     getAllEmail = [clientEmail,'alexis@mediabox.bi','starlink_client_support@mediabox.bi']
                    
#                     for email in getAllEmail:
#                         # Envoyer l'email
#                         context = {
#                             # "MESSAGE":message,
#                             "EMAIL": email, # par defaut, on peut récupérer l'email du client si disponible
#                             "TEMPLATE": template,
#                             "TOT_CONSOMMATION": total_consumed_gb,
#                             "MON_BOUQUET": totalAmountGB,
#                             "SUBJECT": subject,
#                             "NOM_SITE":site,
#                             # "NOM_CLIENT":personne_contact,
#                             "NOM_ENTREPRISE":nom_condition,  
#                             "YEAR":timezone.now().year,
#                         }
#                         # send=True
#                         send = send_email_auto(context)
                    
#                     # Stocker la notification en base
#                     notification = starlink_notification_consommation.objects.create(
#                         service_line=service_line,
#                         site=site,
#                         client_id_id=client.id if client else None,
#                         code_client=code_client,
#                         type=notification_type,
#                         percentage=round(percentage, 1),
#                         data_usage=total_consumed_gb,
#                         data_limit=totalAmountGB,
#                         message=subject,
#                         status=1,  # Envoyé
#                         startDateUtc=startDateUtc,
#                         expirationDateUtc=expirationDateUtc
#                     )
                    
#                     notifications_envoyees.append({
#                         'service_line': service_line,
#                         'site': site,
#                         'type': notification_type,
#                         'percentage': round(percentage, 2),
#                         'consumed_gb': round(total_consumed_gb, 2),
#                         'limit_gb': totalAmountGB
#                     })
                
#             except Exception as e:
#                 erreurs.append({
#                     'service_line': abonnement.service_line,
#                     'error': str(e)
#                 })
#                 continue
        
#         return Response({
#             'status': 'success',
#             'total_abonnements': len(abonnements),
#             # 'data': current_cycle_data,
#             'notifications_envoyees': len(notifications_envoyees),
#             'erreurs': len(erreurs),
#             'details_notifications': notifications_envoyees,
#             'details_erreurs': erreurs
#         })
        
#     except Exception as e:
#         return Response({
#             'status': 'error',
#             'message': f"Erreur interne: {str(e)}"
#         }, status=500)


# # @api_view(['GET'])
# # def starlink_notification_abonnement_cron(request):
#     try:
#         abonnements = StarlinkClientKitAbonnement.objects.filter(statut=1).order_by('-id')[:20]

#         notifications_envoyees = []
#         current_cycle_data     = []
#         erreurs                = []

#         for abonnement in abonnements:
#             try:
#                 service_line = abonnement.service_line
#                 site         = abonnement.site
#                 code_client  = abonnement.code_client
#                 client       = abonnement.client_id
#                 clientEmail  = client.email if client else None

#                 nom_condition = (
#                     client.nom
#                     if not client.personne_contact
#                     else f"{client.personne_contact}-{client.nom}"
#                 ) if client else "Client inconnu"

#                 # ── Appel API ────────────────────────────────────────────────
#                 response = requests.get(
#                     f"https://apps.mediabox.bi:8030/starlink/usage/?sl={service_line}",
#                     timeout=30
#                 )

#                 if response.status_code != 200:
#                     erreurs.append({'service_line': service_line, 'error': f'HTTP {response.status_code}'})
#                     continue

#                 data    = response.json()
#                 results = data.get('content', {}).get('results', [])

#                 if not results:
#                     erreurs.append({'service_line': service_line, 'error': 'Aucun résultat dans la réponse'})
#                     continue

#                 service_data   = results[0]
#                 billing_cycles = service_data.get('billingCycles', [])

#                 if not billing_cycles:
#                     erreurs.append({'service_line': service_line, 'error': 'Aucun cycle de facturation'})
#                     continue

#                 # ── FIX : lire dataPoolUsage depuis le cycle en cours ────────
#                 # Structure réelle : billingCycles[-1].dataPoolUsage[0].dataBlocks
#                 # et NON servicePlan.dataPoolUsage
#                 current_cycle      = billing_cycles[-1]
#                 data_pool_list     = current_cycle.get('dataPoolUsage', [])

#                 if not data_pool_list:
#                     erreurs.append({'service_line': service_line, 'error': 'dataPoolUsage vide dans le cycle courant'})
#                     continue

#                 # dataPoolUsage est une liste, prendre le premier pool
#                 data_blocks = data_pool_list[0].get('dataBlocks', [])

#                 if not data_blocks:
#                     erreurs.append({'service_line': service_line, 'error': 'Aucun dataBlock dans le cycle courant'})
#                     continue

#                 # ── Calcul consommation sur blocs ACTIFS uniquement ───────────
#                 # Un bloc expiré (ex: cycle précédent réapparu) ne doit pas compter
#                 from datetime import datetime, timezone as dt_timezone
#                 now_iso = datetime.now(dt_timezone.utc).isoformat()

#                 active_blocks = [
#                     b for b in data_blocks
#                     if b.get('expirationDateUtc', '') >= now_iso
#                 ]

#                 # Si aucun bloc actif, prendre tous les blocs (sécurité)
#                 blocks_to_use = active_blocks if active_blocks else data_blocks

#                 total_consumed_gb = round(sum(b.get('consumedAmountGB', 0) for b in blocks_to_use), 2)
#                 total_amount_gb   = round(sum(b.get('totalAmountGB',   0) for b in blocks_to_use), 2)

#                 # Dates : début du plus ancien bloc actif, fin du plus récent
#                 start_dates      = [b['startDateUtc']      for b in blocks_to_use if b.get('startDateUtc')]
#                 expiration_dates = [b['expirationDateUtc'] for b in blocks_to_use if b.get('expirationDateUtc')]
#                 start_date_utc      = min(start_dates)      if start_dates      else None
#                 expiration_date_utc = max(expiration_dates) if expiration_dates else None

#                 percentage = round((total_consumed_gb / total_amount_gb * 100), 1) if total_amount_gb > 0 else 0

#                 current_cycle_data.append({
#                     'service_line':      service_line,
#                     'total_consumed_gb': total_consumed_gb,
#                     'total_amount_gb':   total_amount_gb,
#                     'percentage':        f"{percentage} %",
#                     'nombre_blocs':      len(blocks_to_use),
#                     'startDateUtc':      start_date_utc,
#                     'expirationDateUtc': expiration_date_utc,
#                 })

#                 print(f"[{service_line}] {total_consumed_gb}/{total_amount_gb} GB ({percentage}%) — {len(blocks_to_use)} blocs actifs")

#                 # ── Seuil de notification ────────────────────────────────────
              
#                 if percentage >= 100:
#                     notification_type = 'CRITICAL'
#                 elif percentage >= 70 and percentage < 100:
#                     notification_type = 'WARNING'
#                 else:
#                     continue  # Pas de notification nécessaire

#                 # ── Anti-doublon : ne pas renvoyer si déjà notifié pour ce type ──
#                 deja_notifie = starlink_notification_consommation.objects.filter(
#                     service_line=service_line,
#                     type=notification_type,
#                     client_id=client.id if client else None,
#                 ).first()
                
               

#                 if not deja_notifie:  

#                     # ── Préparer et envoyer l'email ──────────────────────────────
#                     if notification_type == 'WARNING':
#                         template = "starlink_notification_consommation_80.html"
#                         subject  = "Alerte – Utilisation à 70% de votre abonnement Starlink"
#                     else:
#                         template = "starlink_notification_consommation_100.html"
#                         subject  = "Action requise – Abonnement Starlink arrivé à 100%"

#                     # getAllEmail = [clientEmail, 'alexis@mediabox.bi', 'starlink_client_support@mediabox.bi', 'christa@mediabox.bi']
#                     getAllEmail = ['bimotiva1@gmail.com', 'christa@mediabox.bi']

#                     for email in getAllEmail:
#                         context={
#                             "EMAIL":          email,
#                             "TEMPLATE":       template,
#                             "TOT_CONSOMMATION": total_consumed_gb,
#                             "MON_BOUQUET":    total_amount_gb,
#                             "SUBJECT":        subject,
#                             "NOM_SITE":       site,
#                             "NOM_ENTREPRISE": nom_condition,
#                             "YEAR":           timezone.now().year,
#                             "POURCENTAGE":    percentage,
#                             "NOMBRE_BLOCS":   len(blocks_to_use),
#                         }
#                         send_email_auto(context)

#                     # ── Stocker la notification en base ──────────────────────────
#                     starlink_notification_consommation.objects.create(
#                         service_line        = service_line,
#                         site                = site,
#                         client_id_id        = client.id if client else None,
#                         code_client         = code_client,
#                         type                = notification_type,
#                         percentage          = percentage,
#                         data_usage          = total_consumed_gb,
#                         data_limit          = total_amount_gb,
#                         message             = subject,
#                         status              = 1,
#                         startDateUtc        = start_date_utc,
#                         expirationDateUtc   = expiration_date_utc,
#                     )

#                     notifications_envoyees.append({
#                         'service_line': service_line,
#                         'site':         site,
#                         'type':         notification_type,
#                         'percentage':   percentage,
#                         'consumed_gb':  total_consumed_gb,
#                         'limit_gb':     total_amount_gb,
#                         'nombre_blocs': len(blocks_to_use),
#                     })

#             except Exception as e:
#                 erreurs.append({'service_line': abonnement.service_line, 'error': str(e)})
#                 continue

#         return Response({
#             'status':                'success',
#             'total_abonnements':     len(abonnements),
#             'notifications_envoyees': len(notifications_envoyees),
#             'erreurs':               len(erreurs),
#             'current_cycle_data':    current_cycle_data,
#             'details_notifications': notifications_envoyees,
#             'details_erreurs':       erreurs,
#         })

#     except Exception as e:
#         return Response({'status': 'error', 'message': str(e)}, status=500)

@api_view(['GET'])
def starlink_notification_abonnement_cron(request):
    try:
        # Récupérer les abonnements actifs
        abonnements = StarlinkClientKitAbonnement.objects.filter(statut=1).order_by('-id')[:100]  # Limiter à 100 pour éviter les appels API massifs
        
        notifications_envoyees = []
        current_cycle_data = []
        erreurs = []
        
        for abonnement in abonnements:
            try:
                service_line = abonnement.service_line
                site = abonnement.site
                code_client = abonnement.code_client
                client = abonnement.client_id
                
                # Gestion sécurisée de l'email client
                clientEmail = abonnement.client_id.email if abonnement.client_id else None

                # Gestion sécurisée de personne_contact
                if client:
                    personne_contact = getattr(client, 'personne_contact', None) or client.nom
                    nom_condition = (
                        client.nom
                        if not personne_contact or personne_contact == client.nom
                        else f"{personne_contact}-{client.nom}"
                    )
                else:
                    personne_contact = None
                    nom_condition = "Client"
                
                # URL de l'API
                base_url = f"https://apps.mediabox.bi:8030/starlink/usage/?sl={service_line}"
                response = requests.get(base_url, timeout=120)
                
                if response.status_code != 200:
                    erreurs.append({
                        'service_line': service_line,
                        'error': f'HTTP {response.status_code}'
                    })
                    continue
                
                data = response.json()
                
                # Vérifier si la réponse contient des résultats
                content = data.get('content', {})
                results = content.get('results', [])
                
                if not results:
                    erreurs.append({
                        'service_line': service_line,
                        'error': 'Aucune donnée de consommation trouvée'
                    })
                    continue
                
                # Prendre le premier résultat (service line)
                service_data = results[0]
                
                # Récupérer le plan de service
                service_plan = service_data.get('servicePlan', {})
                
                # ✅ CORRECTION: dataPoolUsage peut être dict ou list
                data_pool_usage_raw = service_plan.get('dataPoolUsage', {})
                
                # Initialiser les totaux
                total_amount_gb = 0
                total_consumed_gb = 0
                all_start_dates = []
                all_expiration_dates = []
                total_blocks_count = 0
                details_par_pool = []
                
                # ✅ Convertir en liste pour traitement uniforme
                if isinstance(data_pool_usage_raw, dict):
                    # Si c'est un dictionnaire, le mettre dans une liste
                    data_pool_usage_list = [data_pool_usage_raw]
                elif isinstance(data_pool_usage_raw, list):
                    # Si c'est une liste, l'utiliser directement
                    data_pool_usage_list = data_pool_usage_raw
                else:
                    # Si c'est autre chose, ignorer
                    data_pool_usage_list = []
                    print(f"Warning: dataPoolUsage pour {service_line} est de type {type(data_pool_usage_raw)}")
                
                # ✅ Parcourir CHAQUE dataPoolUsage
                for pool_index, data_pool_usage in enumerate(data_pool_usage_list):
                    if not isinstance(data_pool_usage, dict):
                        continue
                    
                    data_blocks = data_pool_usage.get('dataBlocks', [])
                    pool_account = data_pool_usage.get('accountNumber', 'N/A')
                    pool_id = data_pool_usage.get('dataPoolId', 'N/A')
                    
                    # S'assurer que data_blocks est une liste
                    if not isinstance(data_blocks, list):
                        data_blocks = []
                    
                    pool_total = 0
                    pool_consumed = 0
                    pool_block_count = 0
                    
                    # ✅ Parcourir CHAQUE dataBlock dans ce pool
                    for block_index, data_block in enumerate(data_blocks):
                        if not isinstance(data_block, dict):
                            continue
                        
                        block_total = data_block.get('totalAmountGB', 0)
                        block_consumed = data_block.get('consumedAmountGB', 0)
                        block_start = data_block.get('startDateUtc', None)
                        block_expiration = data_block.get('expirationDateUtc', None)
                        block_type = data_block.get('dataBlockType', 'Unknown')
                        block_id = data_block.get('dataBlockId', 'N/A')
                        
                        pool_total += block_total
                        pool_consumed += block_consumed
                        total_amount_gb += block_total
                        total_consumed_gb += block_consumed
                        total_blocks_count += 1
                        pool_block_count += 1
                        
                        if block_start:
                            all_start_dates.append(block_start)
                        if block_expiration:
                            all_expiration_dates.append(block_expiration)
                        
                        # Log pour debug (optionnel)
                        print(f"  {service_line} - Pool {pool_index+1} - Block {block_index+1} ({block_type}): {block_consumed}/{block_total} GB")
                    
                    if pool_total > 0:
                        details_par_pool.append({
                            'pool_index': pool_index + 1,
                            'account_number': pool_account,
                            'pool_id': pool_id,
                            'total_gb': round(pool_total, 2),
                            'consumed_gb': round(pool_consumed, 2),
                            'nombre_blocs': pool_block_count,
                            'pourcentage': round((pool_consumed / pool_total * 100), 1) if pool_total > 0 else 0
                        })
                
                # Déterminer les dates
                start_date_utc = min(all_start_dates) if all_start_dates else None
                expiration_date_utc = max(all_expiration_dates) if all_expiration_dates else None
                
                # Calculer le pourcentage TOTAL
                percentage = (total_consumed_gb / total_amount_gb * 100) if total_amount_gb > 0 else 0
                
                current_cycle_data.append({
                    'service_line': service_line,
                    'total_consumed_gb': round(total_consumed_gb, 2),
                    'total_amount_gb': round(total_amount_gb, 2),
                    'nombre_pools': len(data_pool_usage_list),
                    'nombre_blocs_total': total_blocks_count,
                    'percentage': f"{round(percentage, 1)} %",
                    'startDateUtc': start_date_utc,
                    'expirationDateUtc': expiration_date_utc
                })
                
                # ✅ Déterminer le type de notification (seuil à 70% comme demandé)
                notification_type = None
                if percentage >= 100:
                    notification_type = 'CRITICAL'
                elif percentage >= 70:
                    notification_type = 'WARNING'
                else:
                    continue  # Pas de notification nécessaire
                
                # Vérifier si notification déjà envoyée récemment
                derniere_notification = starlink_notification_consommation.objects.filter(
                    service_line=service_line,
                    type=notification_type,
                    client_id=client.id if client else None
                ).first()
                
                if not derniere_notification:
                    # Préparer le message
                    if notification_type == 'WARNING':
                        template = "starlink_notification_consommation_80.html"
                        subject = f"Alerte – Utilisation à {round(percentage, 1)}% de votre abonnement Starlink"
                    else:  # CRITICAL
                        template = "starlink_notification_consommation_100.html"
                        subject = f"Action requise – Abonnement Starlink arrivé à {round(percentage, 1)}%"
                    
                    # Liste des destinataires
                    getAllEmail = ['bimotiva1@gmail.com', 'christa@mediabox.bi']
                    # if clientEmail:
                    #     getAllEmail.append(clientEmail)
                    # getAllEmail.append('alexis@mediabox.bi')
                    # getAllEmail.append('starlink_client_support@mediabox.bi')
                    
                    for email in getAllEmail:
                        if email:
                            context = {
                                "EMAIL": email,
                                "TEMPLATE": template,
                                "TOT_CONSOMMATION": round(total_consumed_gb, 2),
                                "MON_BOUQUET": round(total_amount_gb, 2),
                                "SUBJECT": subject,
                                "NOM_SITE": site if site else "Non spécifié",
                                "NOM_ENTREPRISE": nom_condition,
                                "POURCENTAGE": round(percentage, 1),
                                "YEAR": timezone.now().year,
                            }
                            send_email_auto(context)
                    
                    # Stocker la notification
                    if client and client.id:
                        starlink_notification_consommation.objects.create(
                            service_line=service_line,
                            site=site if site else "",
                            client_id_id=client.id,
                            code_client=code_client if code_client else "",
                            type=notification_type,
                            percentage=round(percentage, 1),
                            data_usage=round(total_consumed_gb, 2),
                            data_limit=round(total_amount_gb, 2),
                            message=subject,
                            status=1,
                            startDateUtc=start_date_utc,
                            expirationDateUtc=expiration_date_utc
                        )
                    
                    notifications_envoyees.append({
                        'service_line': service_line,
                        'site': site,
                        'type': notification_type,
                        'percentage': round(percentage, 2),
                        'consumed_gb': round(total_consumed_gb, 2),
                        'limit_gb': round(total_amount_gb, 2),
                        'nombre_pools': len(data_pool_usage_list),
                        'nombre_blocs': total_blocks_count
                    })
                
            except Exception as e:
                erreurs.append({
                    'service_line': abonnement.service_line,
                    'error': str(e),
                    'type_erreur': type(e).__name__
                })
                continue
        
        return Response({
            'status': 'success',
            'total_abonnements': len(abonnements),
            'notifications_envoyees': len(notifications_envoyees),
            'total_pools_parcourus': sum([item.get('nombre_pools', 0) for item in current_cycle_data]),
            'total_blocs_parcourus': sum([item.get('nombre_blocs_total', 0) for item in current_cycle_data]),
            'erreurs': len(erreurs),
            'details_notifications': notifications_envoyees,
            'details_erreurs': erreurs
        })
        
    except Exception as e:
        return Response({
            'status': 'error',
            'message': f"Erreur interne: {str(e)}"
        }, status=500)




#=======================================================================================================================
#=======================================================================================================================
#=======================================================================================================================

# verifier les doublons dans l'API externe starlink
@api_view(['GET'])
def check_api_external_duplicates(request):
    """
    Vérifie les doublons dans l'API externe Starlink pour tous les éléments (toutes les pages).
    Retourne les serviceLineNumber qui apparaissent plus d'une fois.
    """
    base_url = "https://apps.mediabox.bi:8030/starlink/service-lines/"
    errors = []
    all_service_lines = []
    max_pages = 3  # sécurité
    page = 0

    try:
        while page < max_pages:
            url = f"{base_url}?pageIndex={page}&limit=100"
            response = requests.get(url, timeout=(10, 120))
            response.raise_for_status()
            data = response.json()

            content = data.get('content', {})
            results = content.get('results', [])

            if not results:
                break  # aucune donnée → sortir de la boucle

            # Ajouter tous les serviceLineNumber de cette page
            for item in results:
                sl = (item.get('serviceLineNumber') or '').strip()
                if sl:
                    all_service_lines.append(sl)
                else:
                    errors.append(f"serviceLineNumber manquant dans la page {page}")

            # Vérifier si c'est la dernière page
            if content.get('isLastPage', True):
                break

            page += 1  # passer à la page suivante

        # Compter les occurrences sur **toutes les pages**
        counter = Counter(all_service_lines)
        duplicates = {sl: count for sl, count in counter.items() if count > 1}

        return Response({
            'status': 'success',
            'total_api': len(all_service_lines),
            'pages_processed': page + 1,
            'duplicates_count': len(duplicates),
            'duplicates': duplicates,  # dict {serviceLineNumber: nombre d'occurrences}
            'errors': errors
        })

    except requests.exceptions.RequestException as e:
        return Response({
            'status': 'error',
            'message': f"Erreur API externe: {str(e)}"
        }, status=503)

    except Exception as e:
        return Response({
            'status': 'error',
            'message': f"Erreur interne: {str(e)}"
        }, status=500)
