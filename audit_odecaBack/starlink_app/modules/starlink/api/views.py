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


# Mapping des indices pour router metrics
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

# Colonnes User Terminal (H3CellId)
USER_TERMINAL_COLUMNS = [
    "DeviceType", "UtcTimestampNs", "DeviceId", "H3CellId"
    # Ajouter d'autres colonnes si besoin
]

def parse_router_event(event):
    """Convertit un événement router en dict avec lat/lng par défaut"""
    d = dict(zip(ROUTER_COLUMNS, event))
    # Router par défaut : 1 device à Paris
    d["lat"], d["lng"] = 48.8566, 2.3522
    return d

def parse_user_terminal_event(event):
    """Convertit un User Terminal avec H3CellId si possible"""
    d = dict(zip(USER_TERMINAL_COLUMNS, event))
    h3cell = d.get("H3CellId")

    if h3cell is not None:
        try:
            # H3 valide = entier >= 0x800000000000000
            if isinstance(h3cell, str) and h3cell.startswith("0x"):
                h3cell_int = int(h3cell, 16)
            else:
                h3cell_int = int(float(h3cell))

            if h3cell_int >= 0x800000000000000:
                d["lat"], d["lng"] = h3.h3_to_geo(h3cell_int)
            else:
                d["lat"], d["lng"] = None, None

        except Exception:
            d["lat"], d["lng"] = None, None
    else:
        d["lat"], d["lng"] = None, None

    return d

@api_view(['GET'])
def telemetry_metrics_view(request):
    """Endpoint pour récupérer les métriques agrégées Starlink"""
    batch_size = int(request.GET.get("batch_size", 50))
    cursor = request.GET.get("cursor")

    try:
        raw_data = stream_telemetry(batch_size=batch_size, cursor=cursor)
        events = raw_data.get("data", {}).get("values", [])

        metrics = []
        for event in events:
            device_type = event[0]
            if device_type == "r":
                metrics.append(parse_router_event(event))
            elif device_type == "u":
                metrics.append(parse_user_terminal_event(event))

        return Response({
            "count": len(metrics),
            "cursor": raw_data.get("data", {}).get("nextCursor"),
            "results": metrics,
        }, status=status.HTTP_200_OK)

    except Exception as e:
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