import traceback

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from other_modules.email_config import *

from ..starlink_sdk.client import *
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

# @api_view(['GET'])
# def data_usage_view_get_new(request):
#     """
#     Vue API pour récupérer les données d'utilisation
#     """
#     # Récupérer les paramètres de la requête
#     service_line_numbers = request.query_params.get("sl", None)
#     accountNumber = request.query_params.get("acc", None)
#     previous = int(request.query_params.get("previous", 1))
#     page = int(request.query_params.get("page", 0))
#     limit = int(request.query_params.get("limit", 100))


#     # Récupérer les données
#     data = get_data_usage_new(previous, page, limit, service_line_numbers, accountNumber)

#     return Response(data)

from django.core.cache import cache
import hashlib

# Configuration
CACHE_TIMEOUT_ERROR = 60  # 1 minute pour les erreurs
CACHE_TIMEOUT_SUCCESS = 600  # 10 minutes pour les succès
GLOBAL_BLOCK_TIMEOUT = 60  # Blocage global

@api_view(['GET'])
def data_usage_view_get_new(request):
    """
    Vue API optimisée avec cache d'erreur pour briser la boucle des 429.
    """
    # 1. Récupérer et nettoyer les paramètres
    service_line_numbers = request.query_params.get("sl", "")
    accountNumber = request.query_params.get("acc", "")
    previous = int(request.query_params.get("previous", 1))
    page = int(request.query_params.get("page", 0))
    limit = int(request.query_params.get("limit", 100))

    # 2. Créer une clé de cache robuste
    # Inclure uniquement les paramètres qui affectent le résultat
    cache_key_parts = [
        "starlink_usage",
        accountNumber,
        service_line_numbers,
        previous,
        # Ne pas inclure page et limit si le résultat est paginé différemment
        # ou les inclure si nécessaire
    ]
    if page != 0 or limit != 100:
        cache_key_parts.extend([page, limit])
    
    cache_key = hashlib.md5("_".join(map(str, cache_key_parts)).encode()).hexdigest()
    
    # 3. Vérification du cache
    cached_data = cache.get(cache_key)
    if cached_data is not None:
        # Si c'est une erreur 429, retourner avec le bon statut
        if isinstance(cached_data, dict) and cached_data.get("error") == "Too Many Requests":
            # Vérifier si le timeout est dépassé
            error_time = cached_data.get("timestamp", 0)
            if time.time() - error_time < CACHE_TIMEOUT_ERROR:
                return Response(cached_data, status=status.HTTP_429_TOO_MANY_REQUESTS)
            else:
                # Supprimer le cache expiré
                cache.delete(cache_key)
        else:
            return Response(cached_data)

    # 4. Appel Starlink avec backoff
    try:
        data = get_data_usage_new(previous, page, limit, service_line_numbers, accountNumber)
    except Exception as e:
        # Gestion des erreurs réseau
        logger.error(f"Erreur lors de l'appel Starlink: {str(e)}")
        error_data = {
            "error": "Service Unavailable",
            "message": "Impossible de contacter l'API Starlink",
            "timestamp": time.time()
        }
        cache.set(cache_key, error_data, timeout=CACHE_TIMEOUT_ERROR)
        return Response(error_data, status=status.HTTP_503_SERVICE_UNAVAILABLE)

    # 5. Gestion de l'erreur 429
    if isinstance(data, dict) and data.get("error") == "Too Many Requests":
        # Ajouter un timestamp pour gérer l'expiration
        data["timestamp"] = time.time()
        # Utiliser un timeout dynamique basé sur retry-after si disponible
        timeout = data.get("retry_after_seconds", CACHE_TIMEOUT_ERROR)
        cache.set(cache_key, data, timeout=timeout)
        return Response(data, status=status.HTTP_429_TOO_MANY_REQUESTS)

    # 6. Cache normal
    cache.set(cache_key, data, timeout=CACHE_TIMEOUT_SUCCESS)
    return Response(data)




# @api_view(['GET'])
# def data_usage_view_get_new(request):
#     """
#     Vue API optimisée avec cache d'erreur pour briser la boucle des 429.
#     """
#     # 1. Récupérer et nettoyer les paramètres (On ignore client_id ou les trucs qui bougent)
#     service_line_numbers = request.query_params.get("sl", "")
#     accountNumber = request.query_params.get("acc", "")
#     previous = int(request.query_params.get("previous", 1))
#     page = int(request.query_params.get("page", 0))
#     limit = int(request.query_params.get("limit", 100))

#     # 2. Clé de cache stricte
#     cache_key = f"starlink_usage_{accountNumber}_{service_line_numbers}_{previous}_{page}_{limit}"
    
#     # 3. Vérification du cache (Renvoie la data OU l'erreur temporaire stockée)
#     cached_data = cache.get(cache_key)
#     if cached_data:
#         if isinstance(cached_data, dict) and cached_data.get("error") == "Too Many Requests":
#             return Response(cached_data, status=status.HTTP_429_TOO_MANY_REQUESTS)
#         return Response(cached_data)

#     # 4. Appel Starlink
#     data = get_data_usage_new(previous, page, limit, service_line_numbers, accountNumber)

#     # 5. SI STARLINK BLOQUE : On met l'erreur en cache pour 60 secondes !
#     if isinstance(data, dict) and data.get("error") == "Too Many Requests":
#         # On sauvegarde le blocage dans le cache pour ne plus harceler Starlink pendant 1 min
#         cache.set(cache_key, data, timeout=60)
#         return Response(data, status=status.HTTP_429_TOO_MANY_REQUESTS)

#     # 6. Si tout est OK, cache normal de 10 minutes
#     cache.set(cache_key, data, timeout=600)

#     return Response(data)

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
    limit = int(request.GET.get("limit", 100))
    sl = request.GET.get("sl")
    status_filter = request.GET.get("status")
    ut = request.GET.get("ut")

    data = list_user_terminals(page, limit, sl, status_filter, ut)
    return Response(data)


# @api_view(['GET'])
# def user_terminals_view(request):
#     page = int(request.GET.get("page", 0))
#     limit = int(request.GET.get("limit", 100))
#     sl = request.GET.get("sl")
#     status_filter = request.GET.get("status")
#     ut = request.GET.get("ut")
    
#     data = list_user_terminals(page, limit, sl, status_filter, ut)
#     return Response(data)

from urllib.error import HTTPError

@api_view(['GET'])
def user_terminals_view(request):
    page = int(request.GET.get("page", 0))
    limit = int(request.GET.get("limit", 100))
    sl = request.GET.get("sl")
    status_filter = request.GET.get("status")
    ut = request.GET.get("ut")
    
    try:
        data = list_user_terminals(page, limit, sl, status_filter, ut)
        return Response(data)
    except HTTPError as e:
        if e.response.status_code == 429:
            # En cas d'erreur 429, attendre et réessayer
            import time
            time.sleep(5)
            data = list_user_terminals(page, limit, sl, status_filter, ut)
            return Response(data)
        raise e
    
from nyakiriza_app.modules.equipements.models import equipements

@api_view(['GET'])
def insert_telemetry_in_tb_equipement(request):
    """
    Endpoint pour insérer les données de télémétrie dans la table equipements.
    Version utilisant get_or_create pour plus de simplicité.
    """
    try:
        page = 0
        limit = 100
        total_created = 0
        total_updated = 0
        
        for page in range(0, 20):
            data = list_user_terminals(page, limit, sl=None, status=None, ut=None)
            
            if not data.get("content", {}).get("results"):
                break
            
            results = data.get("content", {}).get("results", [])
            
            for item in results:
                # Extraire les données
                device_id = item.get("userTerminalId")
                kit_serial = item.get("kitSerialNumber")
                dish_serial = item.get("dishSerialNumber")
                service_line = item.get("serviceLineNumber")
                
                # Chercher d'abord par device_id (unique)
                if device_id:
                    equipement, created = equipements.objects.get_or_create(
                        device_id=device_id,
                        defaults={
                            'numero_kit': kit_serial,
                            'numero_serie': dish_serial,
                            'ligne_service': service_line,
                            'statut_id_id': 1,  # À adapter
                            'type_equipement_id_id': 1,  # À adapter
                        }
                    )
                    
                    if not created:
                        # Mettre à jour si nécessaire
                        needs_update = False
                        if kit_serial and equipement.numero_kit != kit_serial:
                            equipement.numero_kit = kit_serial
                            needs_update = True
                        if dish_serial and equipement.numero_serie != dish_serial:
                            equipement.numero_serie = dish_serial
                            needs_update = True
                        if service_line and equipement.ligne_service != service_line:
                            equipement.ligne_service = service_line
                            needs_update = True
                        
                        if needs_update:
                            equipement.save()
                            total_updated += 1
                    else:
                        total_created += 1
        
        return Response({
            "message": "Données de télémétrie insérées avec succès.",
            "details": {
                "total_crees": total_created,
                "total_mis_a_jour": total_updated
            }
        }, status=status.HTTP_200_OK)
        
    except Exception as e:
        logger.error(f"Erreur lors de l'insertion des données de télémétrie: {str(e)}")
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


#==============================================================
# @api_view(['GET'])
# def get_stock_summary(request):
#     """Récupère les statistiques pour le dashboard"""
    
#     # Appel à votre API existante
#     data = user_terminals_view(request)
#     terminals = data.get('results', [])
    
#     # Calcul des statistiques
#     total_kits = len(terminals)
#     kits_en_stock = [k for k in terminals if k.get('serviceLineNumber') is None]
#     kits_installes = [k for k in terminals if k.get('serviceLineNumber') is not None]
    
#     # Extraire les numéros de série
#     kit_serials = [k.get('kitSerialNumber') for k in terminals]
    
#     return Response({
#         'statistiques': {
#             'total': total_kits,
#             'en_stock': len(kits_en_stock),
#             'installes': len(kits_installes),
#             'taux_occupation': round(len(kits_installes) / total_kits * 100, 2) if total_kits > 0 else 0,
#         },
#         'kits_en_stock': [
#             {
#                 'kitSerialNumber': k.get('kitSerialNumber'),
#                 'dishSerialNumber': k.get('dishSerialNumber'),
#                 'userTerminalId': k.get('userTerminalId'),
#                 'status': 'En stock'
#             }
#             for k in kits_en_stock
#         ],
#         'kits_installes': [
#             {
#                 'kitSerialNumber': k.get('kitSerialNumber'),
#                 'serviceLineNumber': k.get('serviceLineNumber'),
#                 'dishSerialNumber': k.get('dishSerialNumber'),
#                 'status': 'Installé'
#             }
#             for k in kits_installes[:10]  # Afficher seulement les 10 premiers
#         ]
#     })
# #==============================================================
#==============================================================
# ⭐ NOUVEL ENDPOINT : Récupère TOUS les kits automatiquement
# @api_view(['GET'])
# def sync_all_user_terminals(request):
#     """Synchronise tous les terminaux (gère la pagination automatiquement)"""
#     import time
    
#     client = StarlinkClient()
#     all_results = []
#     page = 0
#     limit = 100
    
#     while True:
#         try:
#             # Récupérer une page
#             data = list_user_terminals(page, limit)
#             content = data.get("content", {})
#             results = content.get("results", [])
#             all_results.extend(results)
            
#             # Vérifier si c'est la dernière page
#             if content.get("isLastPage", True):
#                 break
            
#             page += 1
#             time.sleep(0.5)  # ⏰ Pause de 0.5s entre chaque requête
            
#         except Exception as e:
#             if "429" in str(e):
#                 print(f"Erreur 429, pause de 5 secondes...")
#                 time.sleep(5)
#                 continue
#             raise e
    
#     return Response({
#         "total": len(all_results),
#         "terminals": all_results
#     })

@api_view(['GET'])
def telemetry_view(request):
    batch_size = int(request.data.get("batch_size", 1000))
    cursor = request.data.get("cursor")

    data = stream_telemetry(batch_size, cursor)
    return Response(data)

#=========================================

from .telemetry import (
    stream_once,
    collect_batches,
)


# @api_view(['GET'])
# def telemetry_stream_view(request):
#     batch_size = int(request.data.get("batch_size", 1000))
#     cursor = request.data.get("cursor")

#     data = stream_once(batch_size=batch_size, cursor=cursor)
#     return Response(data, status=status.HTTP_200_OK)
@api_view(['GET'])  # ← changer GET → POST
def telemetry_stream_view(request):
    batch_size = int(request.data.get("batch_size", 1000))
    max_linger_ms = int(request.data.get("max_linger_ms", 15000))  # ← ajouter ce param

    data = stream_once(batch_size=batch_size, max_linger_ms=max_linger_ms)
    return Response(data, status=status.HTTP_200_OK)

# @api_view(['POST'])  # ← changer GET → POST
# def telemetry_stream_view_v2(request):
#     batch_size = int(request.data.get("batch_size", 1000))
#     max_linger_ms = int(request.data.get("max_linger_ms", 15000))  # ← ajouter ce param

#     data = stream_once(batch_size=batch_size, max_linger_ms=max_linger_ms)
#     return Response(data, status=status.HTTP_200_OK)

@api_view(['GET'])
def telemetry_stream_view_v2(request):
    """
    Endpoint proxy pour récupérer les données Starlink.
    POST /starlink/telemetry/stream_v2/
    
    Paramètres optionnels :
    - batch_size: int (défaut: 1000)
    - max_linger_ms: int (défaut: 5000)
    """
    try:
        batch_size = int(request.data.get("batch_size", 1000))
        max_linger_ms = int(request.data.get("max_linger_ms", 5000))
        
        # Limiter pour éviter des temps d'attente trop longs
        batch_size = min(batch_size, 5000)
        max_linger_ms = min(max_linger_ms, 30000)
        
        data = stream_once(batch_size=batch_size, max_linger_ms=max_linger_ms)
        
        return Response(data, status=status.HTTP_200_OK)
        
    except ValueError as e:
        return Response(
            {"error": f"Paramètres invalides: {str(e)}"},
            status=status.HTTP_400_BAD_REQUEST
        )
    except Exception as e:
        logger.error(f"Erreur dans telemetry_stream_view_v2: {e}")
        return Response(
            {"error": str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

def telemetry_stream_view_v2_function(batch_size=1000,max_linger_ms=5000):
    """
    Endpoint proxy pour récupérer les données Starlink.
    POST /starlink/telemetry/stream_v2/
    
    Paramètres optionnels :
    - batch_size: int (défaut: 1000)
    - max_linger_ms: int (défaut: 5000)
    """
    try:
        batch_size = batch_size
        max_linger_ms = max_linger_ms
        
        # Limiter pour éviter des temps d'attente trop longs
        batch_size = min(batch_size, 5000)
        max_linger_ms = min(max_linger_ms, 30000)
        
        data = stream_once(batch_size=batch_size, max_linger_ms=max_linger_ms)
        
        return data
        
    except ValueError as e:
        return Response(
            {"error": f"Paramètres invalides: {str(e)}"},
            status=status.HTTP_400_BAD_REQUEST
        )
    except Exception as e:
        logger.error(f"Erreur dans telemetry_stream_view_v2: {e}")
        return Response(
            {"error": str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['POST']) 
def telemetry_stream_view_v2_001(request):
    """Endpoint proxy - Appel direct à l'API Starlink"""
    try:
        data = StarlinkDirectClient.get_data()
        return Response(data, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
# ============================================================
# VERSION AVEC FALLBACK SUR /stream
# ============================================================

def stream_with_fallback(batch_size: int = 1000, max_linger_ms: int = 5000) -> dict:
    """
    Essaie d'abord /query, puis /stream en cas d'échec.
    """
    client = StarlinkClient()
    
    # Essayer /query d'abord
    try:
        payload = {
            "batchSize": batch_size,
            "maxLingerMs": max_linger_ms,
        }
        return client.post("/public/v2/telemetry/query", json=payload)
    except Exception as e:
        logger.warning(f"/query a échoué: {e}, fallback sur /stream")
        
        # Fallback sur /stream
        try:
            payload = {
                "batchSize": batch_size,
                "maxLingerMs": 15000,
            }
            return client.post("/public/v2/telemetry/stream", json=payload)
        except Exception as e2:
            logger.error(f"/stream a également échoué: {e2}")
            raise

#============================================================


@api_view(['POST'])
def telemetry_stream_view_v2_with_fallback(request):
    """
    Version avec fallback sur /stream si /query échoue.
    """
    try:
        batch_size = int(request.data.get("batch_size", 1000))
        max_linger_ms = int(request.data.get("max_linger_ms", 5000))
        
        batch_size = min(batch_size, 5000)
        max_linger_ms = min(max_linger_ms, 30000)
        
        data = stream_with_fallback(batch_size=batch_size, max_linger_ms=max_linger_ms)
        
        return Response(data, status=status.HTTP_200_OK)
        
    except Exception as e:
        logger.error(f"Erreur: {e}")
        return Response(
            {"error": str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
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

import concurrent.futures
from django.core.cache import cache
from datetime import datetime, timedelta

# @api_view(['GET'])
# def starlink_notification_abonnement_cron(request):
#     start_time = datetime.now()

#     try:
#         # Récupérer les abonnements actifs
#         abonnements = StarlinkClientKitAbonnement.objects.filter(statut=1).order_by('-id')

#         notifications_envoyees = []
#         current_cycle_data = []
#         erreurs = []

#         # ✅ 1. Traitement par lots (batch) pour éviter de surcharger l'API
#         batch_size = 10
#         abonnements_list = list(abonnements)
#         total_abonnements = len(abonnements_list)

#         print(f"Début du traitement de {total_abonnements} abonnements...")

#         for i in range(0, total_abonnements, batch_size):
#             batch = abonnements_list[i:i+batch_size]
#             print(f"Traitement du lot {i//batch_size + 1}/{(total_abonnements + batch_size - 1)//batch_size}")

#             # ✅ 2. Utiliser ThreadPoolExecutor pour les appels API parallèles
#             with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
#                 future_to_abonnement = {
#                     executor.submit(traiter_abonnement, abonnement): abonnement
#                     for abonnement in batch
#                 }

#                 for future in concurrent.futures.as_completed(future_to_abonnement):
#                     abonnement = future_to_abonnement[future]
#                     try:
#                         result = future.result(timeout=30)
#                         if result['type'] == 'notification':
#                             notifications_envoyees.append(result['data'])
#                         elif result['type'] == 'data':
#                             current_cycle_data.append(result['data'])
#                     except Exception as e:
#                         erreurs.append({
#                             'service_line': abonnement.service_line,
#                             'error': str(e),
#                             'type_erreur': type(e).__name__
#                         })

#         elapsed_time = (datetime.now() - start_time).total_seconds()

#         return Response({
#             'status': 'success',
#             'total_abonnements': total_abonnements,
#             'notifications_envoyees': len(notifications_envoyees),
#             'total_pools_parcourus': sum([item.get('nombre_pools', 0) for item in current_cycle_data]),
#             'total_blocs_parcourus': sum([item.get('nombre_blocs_total', 0) for item in current_cycle_data]),
#             'erreurs': len(erreurs),
#             'temps_execution_secondes': round(elapsed_time, 2),
#             'details_notifications': notifications_envoyees,
#             'details_erreurs': erreurs
#         })

#     except Exception as e:
#         return Response({
#             'status': 'error',
#             'message': f"Erreur interne: {str(e)}"
#         }, status=500)


# # ✅ Fonction séparée pour traiter un abonnement (utilisable en parallèle)
# def traiter_abonnement(abonnement):
#     try:
#         service_line = abonnement.service_line
#         site = abonnement.site
#         code_client = abonnement.code_client
#         client = abonnement.client_id

#         # ✅ 3. Vérifier le cache avant appel API
#         cache_key = f"starlink_usage_{service_line}"
#         cached_data = cache.get(cache_key)

#         if cached_data:
#             print(f"Cache hit pour {service_line}")
#             data = cached_data
#         else:
#             # Appel API
#             base_url = f"https://apps.mediabox.bi:8030/starlink/usage/?sl={service_line}"
#             response = requests.get(base_url, timeout=15)  # Timeout réduit

#             if response.status_code != 200:
#                 return {'type': 'error', 'error': f'HTTP {response.status_code}'}

#             data = response.json()

#             # ✅ 4. Mettre en cache pour 1 heure (3600 secondes)
#             cache.set(cache_key, data, 3600)

#         # Vérifier les résultats
#         content = data.get('content', {})
#         results = content.get('results', [])

#         if not results:
#             return {'type': 'error', 'error': 'Aucune donnée de consommation trouvée'}

#         service_data = results[0]
#         service_plan = service_data.get('servicePlan', {})

#         # ✅ 5. Optimisation : Récupérer directement le total du cycle actuel
#         billing_cycles = service_data.get('billingCycles', [])
#         if billing_cycles:
#             current_cycle = billing_cycles[-1]
#             # Utiliser le total déjà calculé par l'API
#             total_priority_gb = current_cycle.get('totalPriorityGB', 0)
#             total_standard_gb = current_cycle.get('totalStandardGB', 0)
#             total_optin_gb = current_cycle.get('totalOptInPriorityGB', 0)
#             total_consumed_gb = total_priority_gb + total_standard_gb + total_optin_gb

#             # Récupérer la limite depuis le dataPoolUsage
#             data_pool_usage_raw = service_plan.get('dataPoolUsage', {})

#             total_amount_gb = 0
#             all_blocks = []

#             if isinstance(data_pool_usage_raw, dict):
#                 data_blocks = data_pool_usage_raw.get('dataBlocks', [])
#                 all_blocks = data_blocks if isinstance(data_blocks, list) else []
#             elif isinstance(data_pool_usage_raw, list):
#                 for pool in data_pool_usage_raw:
#                     if isinstance(pool, dict):
#                         blocks = pool.get('dataBlocks', [])
#                         if isinstance(blocks, list):
#                             all_blocks.extend(blocks)

#             total_amount_gb = sum(block.get('totalAmountGB', 0) for block in all_blocks)

#             # Si total_amount_gb est 0, utiliser usageLimitGB
#             if total_amount_gb == 0:
#                 total_amount_gb = service_plan.get('usageLimitGB', 0)

#             # Dates
#             start_date_utc = current_cycle.get('startDate')
#             expiration_date_utc = current_cycle.get('endDate')

#         else:
#             # Fallback: méthode originale
#             data_pool_usage_raw = service_plan.get('dataPoolUsage', {})
#             total_amount_gb = 0
#             total_consumed_gb = 0
#             all_start_dates = []
#             all_expiration_dates = []
#             total_blocks_count = 0

#             if isinstance(data_pool_usage_raw, dict):
#                 data_pool_usage_list = [data_pool_usage_raw]
#             elif isinstance(data_pool_usage_raw, list):
#                 data_pool_usage_list = data_pool_usage_raw
#             else:
#                 data_pool_usage_list = []

#             for data_pool_usage in data_pool_usage_list:
#                 if not isinstance(data_pool_usage, dict):
#                     continue

#                 data_blocks = data_pool_usage.get('dataBlocks', [])
#                 if not isinstance(data_blocks, list):
#                     continue

#                 for data_block in data_blocks:
#                     if not isinstance(data_block, dict):
#                         continue

#                     total_amount_gb += data_block.get('totalAmountGB', 0)
#                     total_consumed_gb += data_block.get('consumedAmountGB', 0)
#                     total_blocks_count += 1

#                     if data_block.get('startDateUtc'):
#                         all_start_dates.append(data_block.get('startDateUtc'))
#                     if data_block.get('expirationDateUtc'):
#                         all_expiration_dates.append(data_block.get('expirationDateUtc'))

#             start_date_utc = min(all_start_dates) if all_start_dates else None
#             expiration_date_utc = max(all_expiration_dates) if all_expiration_dates else None

#         # Calculer le pourcentage
#         percentage = (total_consumed_gb / total_amount_gb * 100) if total_amount_gb > 0 else 0

#         data_info = {
#             'service_line': service_line,
#             'total_consumed_gb': round(total_consumed_gb, 2),
#             'total_amount_gb': round(total_amount_gb, 2),
#             'percentage': round(percentage, 1),
#             'startDateUtc': start_date_utc,
#             'expirationDateUtc': expiration_date_utc
#         }

#         # Déterminer si notification nécessaire
#         notification_type = None
#         if percentage >= 100:
#             notification_type = 'CRITICAL'
#         elif percentage >= 70:
#             notification_type = 'WARNING'

#         # Gestion des emails
#         clientEmail = abonnement.client_id.email if abonnement.client_id else None

#         if client:
#             personne_contact = getattr(client, 'personne_contact', None) or client.nom
#             nom_condition = (
#                 client.nom
#                 if not personne_contact or personne_contact == client.nom
#                 else f"{personne_contact}-{client.nom}"
#             )
#         else:
#             nom_condition = "N/A"

#         # Vérifier notification déjà envoyée
#         if notification_type:
#             derniere_notification = starlink_notification_consommation.objects.filter(
#                 service_line=service_line,
#                 type=notification_type,
#                 client_id=client.id if client else None
#             ).first()

#             if not derniere_notification:
#                 # Envoyer notification
#                 if notification_type == 'WARNING':
#                     template = "starlink_notification_consommation_80.html"
#                     subject = f"Alerte – Utilisation à 70% de votre abonnement Starlink"
#                 else:
#                     template = "starlink_notification_consommation_100.html"
#                     subject = f"Action requise – Abonnement Starlink arrivé à 100%"

#                 # Envoyer emails (limiter à 2 max pour performance)
#                 emails = ['bimotiva1@gmail.com', 'christa@mediabox.bi',"alexis@mediabox.bi"]

#                 for email in emails:
#                     if email:
#                         context = {
#                             "EMAIL": email,
#                             "TEMPLATE": template,
#                             "TOT_CONSOMMATION": round(total_consumed_gb, 2),
#                             "MON_BOUQUET": round(total_amount_gb, 2),
#                             "SUBJECT": subject,
#                             "NOM_SITE": site if site else "N/A",
#                             "NOM_ENTREPRISE": nom_condition,
#                             "POURCENTAGE": round(percentage, 1),
#                             "YEAR": timezone.now().year,
#                         }
#                         send_email_auto(context)

#                 # Stocker notification
#                 if client and client.id:
#                     starlink_notification_consommation.objects.create(
#                         service_line=service_line,
#                         site=site if site else "",
#                         client_id_id=client.id,
#                         code_client=code_client if code_client else "",
#                         type=notification_type,
#                         percentage=round(percentage, 1),
#                         data_usage=round(total_consumed_gb, 2),
#                         data_limit=round(total_amount_gb, 2),
#                         message=subject,
#                         status=1,
#                         startDateUtc=start_date_utc,
#                         expirationDateUtc=expiration_date_utc
#                     )

#                 return {
#                     'type': 'notification',
#                     'data': {
#                         'service_line': service_line,
#                         'site': site,
#                         'type': notification_type,
#                         'percentage': round(percentage, 2),
#                         'consumed_gb': round(total_consumed_gb, 2),
#                         'limit_gb': round(total_amount_gb, 2),
#                     }
#                 }

#         return {'type': 'data', 'data': data_info}

#     except Exception as e:
#         return {'type': 'error', 'error': str(e)}


import concurrent.futures
from django.core.cache import cache
from datetime import datetime, timedelta

@api_view(['GET'])
def starlink_notification_abonnement_cron(request):
    start_time = datetime.now()

    try:
        abonnements = StarlinkClientKitAbonnement.objects.filter(statut=1).order_by('-id')

        notifications_envoyees = []
        current_cycle_data = []
        erreurs = []

        batch_size = 10
        abonnements_list = list(abonnements)
        total_abonnements = len(abonnements_list)

        print(f"Début du traitement de {total_abonnements} abonnements...")

        for i in range(0, total_abonnements, batch_size):
            batch = abonnements_list[i:i+batch_size]
            print(f"Traitement du lot {i//batch_size + 1}/{(total_abonnements + batch_size - 1)//batch_size}")

            with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
                future_to_abonnement = {
                    executor.submit(traiter_abonnement, abonnement): abonnement
                    for abonnement in batch
                }

                for future in concurrent.futures.as_completed(future_to_abonnement):
                    abonnement = future_to_abonnement[future]
                    try:
                        result = future.result(timeout=30)
                        if result['type'] == 'notification':
                            notifications_envoyees.append(result['data'])
                        elif result['type'] == 'data':
                            current_cycle_data.append(result['data'])
                    except Exception as e:
                        erreurs.append({
                            'service_line': abonnement.service_line,
                            'error': str(e),
                            'type_erreur': type(e).__name__
                        })

        elapsed_time = (datetime.now() - start_time).total_seconds()

        return Response({
            'status': 'success',
            'total_abonnements': total_abonnements,
            'notifications_envoyees': len(notifications_envoyees),
            'total_pools_parcourus': sum([item.get('nombre_pools', 0) for item in current_cycle_data]),
            'total_blocs_parcourus': sum([item.get('nombre_blocs_total', 0) for item in current_cycle_data]),
            'erreurs': len(erreurs),
            'temps_execution_secondes': round(elapsed_time, 2),
            'details_notifications': notifications_envoyees,
            'details_erreurs': erreurs
        })

    except Exception as e:
        return Response({
            'status': 'error',
            'message': f"Erreur interne: {str(e)}"
        }, status=500)


def traiter_abonnement(abonnement):
    try:
        service_line = abonnement.service_line
        site = abonnement.site
        code_client = abonnement.code_client
        client = abonnement.client_id

        # Cache pour éviter les appels API répétés
        cache_key = f"starlink_usage_{service_line}"
        cached_data = cache.get(cache_key)

        if cached_data:
            print(f"Cache hit pour {service_line}")
            data = cached_data
        else:
            base_url = f"https://apps.mediabox.bi:8030/starlink/usage/?sl={service_line}"
            response = requests.get(base_url, timeout=15)

            if response.status_code != 200:
                return {'type': 'error', 'error': f'HTTP {response.status_code}'}

            data = response.json()
            cache.set(cache_key, data, 3600)

        content = data.get('content', {})
        results = content.get('results', [])

        if not results:
            return {'type': 'error', 'error': 'Aucune donnée de consommation trouvée'}

        service_data = results[0]
        service_plan = service_data.get('servicePlan', {})

        billing_cycles = service_data.get('billingCycles', [])
        if billing_cycles:
            current_cycle = billing_cycles[-1]
            total_priority_gb = current_cycle.get('totalPriorityGB', 0)
            total_standard_gb = current_cycle.get('totalStandardGB', 0)
            total_optin_gb = current_cycle.get('totalOptInPriorityGB', 0)
            total_consumed_gb = total_priority_gb + total_standard_gb + total_optin_gb

            data_pool_usage_raw = service_plan.get('dataPoolUsage', {})
            total_amount_gb = 0
            all_blocks = []

            if isinstance(data_pool_usage_raw, dict):
                data_blocks = data_pool_usage_raw.get('dataBlocks', [])
                all_blocks = data_blocks if isinstance(data_blocks, list) else []
            elif isinstance(data_pool_usage_raw, list):
                for pool in data_pool_usage_raw:
                    if isinstance(pool, dict):
                        blocks = pool.get('dataBlocks', [])
                        if isinstance(blocks, list):
                            all_blocks.extend(blocks)
                            # ICI

            total_amount_gb = sum(block.get('totalAmountGB', 0) for block in all_blocks)

            if total_amount_gb == 0:
                total_amount_gb = service_plan.get('usageLimitGB', 0)

            start_date_utc = current_cycle.get('startDate')
            expiration_date_utc = current_cycle.get('endDate')

        else:
            data_pool_usage_raw = service_plan.get('dataPoolUsage', {})
            total_amount_gb = 0
            total_consumed_gb = 0
            all_start_dates = []
            all_expiration_dates = []

            if isinstance(data_pool_usage_raw, dict):
                data_pool_usage_list = [data_pool_usage_raw]
            elif isinstance(data_pool_usage_raw, list):
                data_pool_usage_list = data_pool_usage_raw
            else:
                data_pool_usage_list = []

            for data_pool_usage in data_pool_usage_list:
                if not isinstance(data_pool_usage, dict):
                    continue

                data_blocks = data_pool_usage.get('dataBlocks', [])
                if not isinstance(data_blocks, list):
                    continue

                for data_block in data_blocks:
                    if not isinstance(data_block, dict):
                        continue

                    total_amount_gb += data_block.get('totalAmountGB', 0)
                    total_consumed_gb += data_block.get('consumedAmountGB', 0)

                    if data_block.get('startDateUtc'):
                        all_start_dates.append(data_block.get('startDateUtc'))
                    if data_block.get('expirationDateUtc'):
                        all_expiration_dates.append(data_block.get('expirationDateUtc'))

            start_date_utc = min(all_start_dates) if all_start_dates else None
            expiration_date_utc = max(all_expiration_dates) if all_expiration_dates else None

        percentage = (total_consumed_gb / total_amount_gb * 100) if total_amount_gb > 0 else 0

        data_info = {
            'service_line': service_line,
            'total_consumed_gb': round(total_consumed_gb, 2),
            'total_amount_gb': round(total_amount_gb, 2),
            'percentage': round(percentage, 1),
            'startDateUtc': start_date_utc,
            'expirationDateUtc': expiration_date_utc
        }

        notification_type = None
        if percentage >= 100:
            notification_type = 'CRITICAL'
        elif percentage >= 70:
            notification_type = 'WARNING'

        clientEmail = abonnement.client_id.email if abonnement.client_id else None

        if client:
            personne_contact = getattr(client, 'personne_contact', None) or client.nom
            nom_condition = (
                client.nom
                if not personne_contact or personne_contact == client.nom
                else f"{personne_contact}-{client.nom}"
            )
        else:
            nom_condition = "N/A"

        if notification_type:
            # ✅ FIX 1 — Lock distribué pour éviter la race condition entre threads
            lock_key = f"notif_lock_{service_line}_{notification_type}_{start_date_utc}"
            lock_acquired = cache.add(lock_key, True, timeout=300)  # atomique

            if not lock_acquired:
                # Un autre thread traite déjà cette notification, on skip
                print(f"Lock déjà pris pour {service_line} / {notification_type}, skip.")
                return {'type': 'data', 'data': data_info}

            try:
                # ✅ FIX 2 — Filtrer par cycle (startDateUtc) pour ne pas bloquer les cycles futurs
                derniere_notification = starlink_notification_consommation.objects.filter(
                    service_line=service_line,
                    type=notification_type,
                    client_id=client.id if client else None,
                    startDateUtc=start_date_utc,  # ← clé : isolé par cycle
                ).first()

                if derniere_notification:
                    # Déjà envoyée pour ce cycle, on ne renvoie pas
                    return {'type': 'data', 'data': data_info}

                if notification_type == 'WARNING':
                    template = "starlink_notification_consommation_80.html"
                    subject = f"Alerte – Utilisation à 70% de votre abonnement Starlink"
                else:
                    template = "starlink_notification_consommation_100.html"
                    subject = f"Action requise – Abonnement Starlink arrivé à 100%"

                # emails = ['bimotiva1@gmail.com', 'christa@mediabox.bi', "alexis@mediabox.bi"]
                emails = [clientEmail,'christa@mediabox.bi', "alexis@mediabox.bi","starlink_client_support@mediabox.bi"]

                for email in emails:
                    if email:
                        context = {
                            "EMAIL": email,
                            "TEMPLATE": template,
                            "TOT_CONSOMMATION": round(total_consumed_gb, 2),
                            "MON_BOUQUET": round(total_amount_gb, 2),
                            "SUBJECT": subject,
                            "NOM_SITE": site if site else "N/A",
                            "NOM_ENTREPRISE": nom_condition,
                            "POURCENTAGE": round(percentage, 1),
                            "YEAR": timezone.now().year,
                        }
                        send_email_auto(context)

                if client and client.id:
                    # ✅ FIX 3 — get_or_create pour éviter les doublons DB même si le cache tombe
                    obj, created = starlink_notification_consommation.objects.get_or_create(
                        service_line=service_line,
                        type=notification_type,
                        client_id_id=client.id,
                        startDateUtc=start_date_utc,
                        defaults={
                            'site': site if site else "",
                            'code_client': code_client if code_client else "",
                            'percentage': round(percentage, 1),
                            'data_usage': round(total_consumed_gb, 2),
                            'data_limit': round(total_amount_gb, 2),
                            'message': subject,
                            'status': 1,
                            'expirationDateUtc': expiration_date_utc,
                        }
                    )

                    if not created:
                        # Ligne créée entre le check et le get_or_create (ultra rare), on skip
                        return {'type': 'data', 'data': data_info}

                return {
                    'type': 'notification',
                    'data': {
                        'service_line': service_line,
                        'site': site,
                        'type': notification_type,
                        'percentage': round(percentage, 2),
                        'consumed_gb': round(total_consumed_gb, 2),
                        'limit_gb': round(total_amount_gb, 2),
                    }
                }

            finally:
                # ✅ Toujours libérer le lock, même en cas d'exception
                cache.delete(lock_key)

        return {'type': 'data', 'data': data_info}

    except Exception as e:
        return {'type': 'error', 'error': str(e)}



def traiter_abonnement_use_consomation(service_line):
    try:
      

        # Cache pour éviter les appels API répétés
        cache_key = f"starlink_usage_{service_line}"
        cached_data = cache.get(cache_key)
        data_info=[]
        if cached_data:
            print(f"Cache hit pour {service_line}")
            data = cached_data
        else:
            base_url = f"https://apps.mediabox.bi:8030/starlink/usage/?sl={service_line}"
            response = requests.get(base_url, timeout=15)

            if response.status_code != 200:
                return {'type': 'error', 'error': f'HTTP {response.status_code}'}

            data = response.json()
            cache.set(cache_key, data, 3600)

        content = data.get('content', {})
        results = content.get('results', [])

        if not results:
            return {'type': 'error', 'error': 'Aucune donnée de consommation trouvée'}

        service_data = results[0]
        service_plan = service_data.get('servicePlan', {})

        billing_cycles = service_data.get('billingCycles', [])
        if billing_cycles:
            current_cycle = billing_cycles[-1]
            total_priority_gb = current_cycle.get('totalPriorityGB', 0)
            total_standard_gb = current_cycle.get('totalStandardGB', 0)
            total_optin_gb = current_cycle.get('totalOptInPriorityGB', 0)
            total_consumed_gb = total_priority_gb + total_standard_gb + total_optin_gb

            data_pool_usage_raw = service_plan.get('dataPoolUsage', {})
            total_amount_gb = 0
            all_blocks = []

            if isinstance(data_pool_usage_raw, dict):
                data_blocks = data_pool_usage_raw.get('dataBlocks', [])
                all_blocks = data_blocks if isinstance(data_blocks, list) else []
            elif isinstance(data_pool_usage_raw, list):
                for pool in data_pool_usage_raw:
                    if isinstance(pool, dict):
                        blocks = pool.get('dataBlocks', [])
                        if isinstance(blocks, list):
                            all_blocks.extend(blocks)

            total_amount_gb = sum(block.get('totalAmountGB', 0) for block in all_blocks)

            if total_amount_gb == 0:
                total_amount_gb = service_plan.get('usageLimitGB', 0)

            start_date_utc = current_cycle.get('startDate')
            expiration_date_utc = current_cycle.get('endDate')

        else:
            data_pool_usage_raw = service_plan.get('dataPoolUsage', {})
            total_amount_gb = 0
            total_consumed_gb = 0
            all_start_dates = []
            all_expiration_dates = []

            if isinstance(data_pool_usage_raw, dict):
                data_pool_usage_list = [data_pool_usage_raw]
            elif isinstance(data_pool_usage_raw, list):
                data_pool_usage_list = data_pool_usage_raw
            else:
                data_pool_usage_list = []

            for data_pool_usage in data_pool_usage_list:
                if not isinstance(data_pool_usage, dict):
                    continue

                data_blocks = data_pool_usage.get('dataBlocks', [])
                if not isinstance(data_blocks, list):
                    continue

                for data_block in data_blocks:
                    if not isinstance(data_block, dict):
                        continue

                    total_amount_gb += data_block.get('totalAmountGB', 0)
                    total_consumed_gb += data_block.get('consumedAmountGB', 0)

                    if data_block.get('startDateUtc'):
                        all_start_dates.append(data_block.get('startDateUtc'))
                    if data_block.get('expirationDateUtc'):
                        all_expiration_dates.append(data_block.get('expirationDateUtc'))

            start_date_utc = min(all_start_dates) if all_start_dates else None
            expiration_date_utc = max(all_expiration_dates) if all_expiration_dates else None

        percentage = (total_consumed_gb / total_amount_gb * 100) if total_amount_gb > 0 else 0

        

        return data_info

    except Exception as e:
        return {'type': 'error', 'error': str(e)}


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
