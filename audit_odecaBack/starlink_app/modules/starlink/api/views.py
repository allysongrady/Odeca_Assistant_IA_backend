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


ROUTER_COLUMNS = [
    "DeviceType","UtcTimestampNs","DeviceId","WifiUptimeS","WifiSoftwareVersion",
    "WifiHardwareVersion","WifiIsRepeater","WifiHopsFromController","WifiIsBypassed",
    "InternetPingDropRate","InternetPingLatencyMs","WifiPopPingDropRate","WifiPopPingLatencyMs",
    "DishPingDropRate","DishPingLatencyMs","Clients","Clients2Ghz","Clients5Ghz","ClientsEth",
    "WanRxBytes","WanTxBytes","Clients2GhzRxRateMbpsMin","Clients2GhzRxRateMbpsMax",
    "Clients2GhzRxRateMbpsAvg","Clients2GhzTxRateMbpsMin","Clients2GhzTxRateMbpsMax",
    "Clients2GhzTxRateMbpsAvg","Clients5GhzRxRateMbpsMin","Clients5GhzRxRateMbpsMax",
    "Clients5GhzRxRateMbpsAvg","Clients5GhzTxRateMbpsMin","Clients5GhzTxRateMbpsMax",
    "Clients5GhzTxRateMbpsAvg","Clients2GhzSignalStrengthMin","Clients2GhzSignalStrengthMax",
    "Clients2GhzSignalStrengthAvg","Clients5GhzSignalStrengthMin","Clients5GhzSignalStrengthMax",
    "Clients5GhzSignalStrengthAvg","DishId","ActiveAlerts"
]

def parse_router_event(event, ut_map: dict):
    """
    Convertit un événement routeur en dict avec métriques clés.
    ut_map: dict DeviceId -> (lat, lng) pour les UT
    """
    d = dict(zip(ROUTER_COLUMNS, event))

    # Associer la lat/lng via le DishId
    dish_id = d.get("DishId")
    if dish_id and dish_id in ut_map:
        d["lat"], d["lng"] = ut_map[dish_id]
    else:
        d["lat"], d["lng"] = None, None

    return d

def parse_user_terminal_event(event):
    """
    Convertit un UT en dict avec lat/lng calculé depuis H3CellId.
    """
    d = dict(zip([
        "DeviceType", "UtcTimestampNs", "DeviceId",
        "DownlinkThroughput", "UplinkThroughput", "PingDropRateAvg",
        "PingLatencyMsAvg", "ObstructionPercentTime", "Uptime", "SignalQuality",
        "H3CellId", "SecondsUntilSwupdateRebootPossible", "RunningSoftwareVersion", "ActiveAlerts"
    ], event))

    h3cell = d.get("H3CellId")
    if h3cell:
        try:
            d["lat"], d["lng"] = h3.h3_to_geo(int(h3cell))
        except Exception:
            d["lat"], d["lng"] = None, None
    else:
        d["lat"], d["lng"] = None, None

    return d

@api_view(['GET'])
def telemetry_metrics_view(request):
    """
    Retourne les métriques agrégées de télémétrie Starlink
    (clients, débits, signal, WAN) avec lat/lng correct pour routers.
    """
    batch_size = int(request.GET.get("batch_size", 50))
    cursor = request.GET.get("cursor")

    try:
        raw_data = stream_telemetry(batch_size=batch_size, cursor=cursor)
        events = raw_data.get("data", {}).get("values", [])

        ut_map = {}
        routers = []

        for event in events:
            device_type = event[0]
            if device_type == "u":
                ut = parse_user_terminal_event(event)
                ut_map[ut["DeviceId"]] = (ut["lat"], ut["lng"])
            elif device_type == "r":
                routers.append(event)

        # Parse routers avec UT map
        metrics = [parse_router_event(r, ut_map) for r in routers]

        # Si aucun router dans batch, créer un router par défaut
        if not metrics and routers:
            metrics.append(parse_router_event(routers[0], ut_map))

        return Response({
            "count": len(metrics),
            "cursor": raw_data.get("data", {}).get("nextCursor"),
            "results": metrics
        }, status=status.HTTP_200_OK)

    except Exception as e:
        return Response(
            {"error": str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


#============================================================

# import h3

# # Mapping des indices pour router metrics
# ROUTER_COLUMNS = [
#     "DeviceType","UtcTimestampNs","DeviceId","WifiUptimeS","WifiSoftwareVersion",
#     "WifiHardwareVersion","WifiIsRepeater","WifiHopsFromController","WifiIsBypassed",
#     "InternetPingDropRate","InternetPingLatencyMs","WifiPopPingDropRate","WifiPopPingLatencyMs",
#     "DishPingDropRate","DishPingLatencyMs","Clients","Clients2Ghz","Clients5Ghz","ClientsEth",
#     "WanRxBytes","WanTxBytes","Clients2GhzRxRateMbpsMin","Clients2GhzRxRateMbpsMax",
#     "Clients2GhzRxRateMbpsAvg","Clients2GhzTxRateMbpsMin","Clients2GhzTxRateMbpsMax",
#     "Clients2GhzTxRateMbpsAvg","Clients5GhzRxRateMbpsMin","Clients5GhzRxRateMbpsMax",
#     "Clients5GhzRxRateMbpsAvg","Clients5GhzTxRateMbpsMin","Clients5GhzTxRateMbpsMax",
#     "Clients5GhzTxRateMbpsAvg","Clients2GhzSignalStrengthMin","Clients2GhzSignalStrengthMax",
#     "Clients2GhzSignalStrengthAvg","Clients5GhzSignalStrengthMin","Clients5GhzSignalStrengthMax",
#     "Clients5GhzSignalStrengthAvg","DishId","ActiveAlerts"
# ]

# # def parse_router_event(event):
# #     """Convertit un événement routeur en dict avec métriques clés"""
# #     d = dict(zip(ROUTER_COLUMNS, event))
# #     # Convertir H3 en lat/lng si DishId existe
# #     h3cell = d.get("DishId")
# #     if h3cell:
# #         try:
# #             d["lat"], d["lng"] = h3.h3_to_geo(int(h3cell))
# #         except:
# #             d["lat"], d["lng"] = None, None
# #     return d

# def parse_router_event(event):
#     """Convertit un événement routeur en dict avec métriques clés"""
#     d = dict(zip(ROUTER_COLUMNS, event))
    
#     # Seulement User Terminal a H3CellId
#     if d.get("DeviceType") == "u":
#         h3cell = d.get("H3CellId")
#         if h3cell:
#             try:
#                 d["lat"], d["lng"] = h3.h3_to_geo(h3cell)
#             except Exception as e:
#                 d["lat"], d["lng"] = None, None
#     else:
#         # Pour les routeurs lat/lng non disponibles
#         d["lat"], d["lng"] = None, None
    
#     return d


# @api_view(['GET'])
# def telemetry_metrics_view(request):
#     """
#     Retourne les métriques agrégées de télémétrie Starlink
#     (clients, débits, signal, WAN)
#     """
#     batch_size = int(request.GET.get("batch_size", 50))
#     cursor = request.GET.get("cursor")

#     try:
#         # Wrapper simple qui crée le client
#         raw_data = stream_telemetry(batch_size=batch_size, cursor=cursor)

#         events = raw_data.get("data", {}).get("values", [])
#         metrics = []

#         for event in events:
#             device_type = event[0]
#             if device_type == "r":  # Router
#                 metrics.append(parse_router_event(event))
#             # Optionnel : tu peux parser les user terminals 'u' ici si besoin

#         return Response({
#             "count": len(metrics),
#             "cursor": raw_data.get("data", {}).get("nextCursor"),
#             "results": metrics,
#         }, status=status.HTTP_200_OK)

#     except Exception as e:
#         return Response(
#             {"error": str(e)},
#             status=status.HTTP_500_INTERNAL_SERVER_ERROR
#         )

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