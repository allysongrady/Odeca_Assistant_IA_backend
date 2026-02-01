from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from ..starlink_sdk.client import StarlinkClient
from .telemetry import aggregate_router_metrics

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
    data = list_service_lines()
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

# ============================================================================
# CONFIGURATION DES COLONNES
# ============================================================================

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
    "DeviceType", "UtcTimestampNs", "DeviceId", "H3CellId"
]


# ============================================================================
# FONCTIONS DE PARSING
# ============================================================================

def parse_router_event(event):
    """
    Parse un événement routeur (DeviceType = 'r')
    Extrait le DishId pour association ultérieure avec le User Terminal
    """
    d = dict(zip(ROUTER_COLUMNS, event))
    
    # Ne pas définir lat/lng ici - sera fait dans post-processing
    # après avoir associé avec le User Terminal via DishId
    d["lat"], d["lng"] = None, None
    
    return d


def find_h3_or_coords(event):
    """
    Cherche des coordonnées valides dans tout l'événement
    Retourne (lat, lng) ou (None, None)
    """
    # Stratégie 1: Chercher une cellule H3 valide
    for value in event:
        if isinstance(value, int) and value >= 0x800000000000000:
            try:
                lat, lng = h3.h3_to_geo(value)
                if -90 <= lat <= 90 and -180 <= lng <= 180:
                    return lat, lng
            except:
                continue
    
    # Stratégie 2: Chercher des coordonnées lat/lng directes
    for i in range(len(event) - 1):
        val1, val2 = event[i], event[i + 1]
        if isinstance(val1, (int, float)) and isinstance(val2, (int, float)):
            if -90 <= val1 <= 90 and -180 <= val2 <= 180:
                if abs(val1) > 0.001 or abs(val2) > 0.001:
                    return float(val1), float(val2)
    
    return None, None


def parse_user_terminal_event(event):
    """
    Parse un événement user terminal (DeviceType = 'u')
    Essaie d'extraire lat/lng de H3CellId ou d'autres colonnes
    """
    d = dict(zip(USER_TERMINAL_COLUMNS, event))
    
    # Chercher des coordonnées dans tout l'événement
    lat, lng = find_h3_or_coords(event)
    
    d["lat"] = lat
    d["lng"] = lng
    
    return d


def associate_router_to_dish_location(metrics):
    """
    Associe chaque routeur à son User Terminal via DishId
    et copie les coordonnées lat/lng du terminal vers le routeur
    
    Args:
        metrics: Liste de tous les événements parsés (routeurs + user terminals)
    
    Returns:
        metrics: Liste mise à jour avec lat/lng pour les routeurs
    """
    # Créer un mapping DeviceId → coordonnées pour les user terminals
    terminal_locations = {}
    
    for metric in metrics:
        if metric.get("DeviceType") == "u":
            device_id = metric.get("DeviceId")
            lat = metric.get("lat")
            lng = metric.get("lng")
            
            if device_id and lat is not None and lng is not None:
                terminal_locations[device_id] = (lat, lng)
    
    # Associer les routeurs à leurs user terminals
    for metric in metrics:
        if metric.get("DeviceType") == "r":
            dish_id = metric.get("DishId")
            
            if dish_id and dish_id in terminal_locations:
                # Copier les coordonnées du user terminal
                lat, lng = terminal_locations[dish_id]
                metric["lat"] = lat
                metric["lng"] = lng
    
    return metrics


# ============================================================================
# VUE API
# ============================================================================

@api_view(['GET'])
def telemetry_metrics_view(request):
    """
    Endpoint pour récupérer les métriques agrégées Starlink
    
    Paramètres:
        - batch_size: nombre d'événements à retourner (défaut: 50)
        - cursor: curseur pour la pagination
        - debug: true pour activer le debug
    
    Logique:
        1. Parse tous les événements (routeurs + user terminals)
        2. Extrait les coordonnées des user terminals
        3. Associe les routeurs à leurs user terminals via DishId
        4. Copie les coordonnées du terminal vers le routeur
    
    Retourne:
        {
            "count": int,
            "cursor": str|null,
            "results": [
                {
                    "DeviceType": "r"|"u",
                    "DeviceId": str,
                    "DishId": str (pour routeurs),
                    "lat": float|null,
                    "lng": float|null,
                    ...
                }
            ]
        }
    """
    batch_size = int(request.GET.get("batch_size", 50))
    cursor = request.GET.get("cursor")
    debug = request.GET.get("debug", "false").lower() == "true"
    
    try:
        raw_data = stream_telemetry(batch_size=batch_size, cursor=cursor)
        events = raw_data.get("data", {}).get("values", [])
        
        # Mode debug: afficher la structure
        if debug:
            print("\n" + "="*80)
            print("DEBUG MODE ACTIVÉ")
            print("="*80)
            
            # Afficher un exemple de chaque type
            for device_type in ["r", "u"]:
                for event in events:
                    if event and event[0] == device_type:
                        print(f"\nType '{device_type}' - {len(event)} colonnes:")
                        for i, val in enumerate(event[:10]):  # Premiers 10 champs
                            print(f"  [{i:2d}] {str(val)[:50]:50} | {type(val).__name__}")
                        if len(event) > 10:
                            print(f"  ... et {len(event) - 10} autres colonnes")
                        break
            print("="*80 + "\n")
        
        # Phase 1: Parser tous les événements
        metrics = []
        
        for event in events:
            if not event:
                continue
            
            device_type = event[0]
            
            if device_type == "r":
                metrics.append(parse_router_event(event))
            
            elif device_type == "u":
                metrics.append(parse_user_terminal_event(event))
        
        # Phase 2: Associer routeurs → user terminals via DishId
        metrics = associate_router_to_dish_location(metrics)
        
        # Statistiques si debug
        if debug:
            routers = [m for m in metrics if m.get("DeviceType") == "r"]
            terminals = [m for m in metrics if m.get("DeviceType") == "u"]
            
            routers_with_location = sum(1 for r in routers if r.get("lat") is not None)
            terminals_with_location = sum(1 for t in terminals if t.get("lat") is not None)
            
            print(f"\n📊 STATISTIQUES:")
            print(f"  Routeurs: {len(routers)} total, {routers_with_location} avec localisation")
            print(f"  User Terminals: {len(terminals)} total, {terminals_with_location} avec localisation")
            print()
        
        return Response({
            "count": len(metrics),
            "cursor": raw_data.get("data", {}).get("nextCursor"),
            "results": metrics,
        }, status=status.HTTP_200_OK)
    
    except Exception as e:
        import traceback
        traceback.print_exc()
        
        return Response(
            {"error": str(e)},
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