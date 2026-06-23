
import requests
import json
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view

import logging
logger = logging.getLogger(__name__)

# ============================================================
# CONSTANTES
# ============================================================

STARLINK_ENDPOINT = "https://apps.mediabox.bi:8030/starlink/telemetry/stream_v2/"

# Mapping des alertes
ALERT_MAPPING = {
    50: "ethernet_slow_10mbps",
    51: "ethernet_slow_100mbps",
    52: "power_supply_thermal_throttling",
    53: "actuator_motor_stuck",
    54: "mast_not_vertical",
    55: "disabled_no_active_service_line",
    56: "disabled_too_far_from_service_address",
    57: "disabled_no_service_in_ocean",
    60: "disabled_moving_too_fast",
    61: "power_disconnect_detected",
    62: "pop_change",
    63: "unable_to_align",
    66: "high_time_obstruction",
    80: "thermal_shutdown",
    81: "thermal_throttling",
    82: "software_update_reboot_pending",
    83: "disabled_blocked_country",
    84: "disabled_data_usage_exceeded_quota",
    89: "disabled_cell_is_disabled",
    93: "disabled_roam_restricted",
    94: "disabled_unknown_location",
    95: "disabled_account_disabled",
    96: "disabled_unsupported_version",
    97: "data_overage_rate_limited",
}

ALERT_FRENCH = {
    55: "🔴 Ligne de service inactive",
    66: "🟠 Obstruction élevée",
    97: "🟡 Dépassement de quota",
    63: "🔴 Impossible de s'aligner",
    54: "🟠 Mât non vertical",
    53: "🔴 Moteur d'orientation bloqué",
    52: "🔴 Surchauffe alimentation",
    80: "🔴 Arrêt thermique",
    81: "🟠 Limitation thermique",
    82: "🟡 Mise à jour en attente",
    60: "🔴 Déplacement trop rapide",
    61: "🔴 Déconnexion d'alimentation",
    56: "🔴 Trop loin de l'adresse de service",
    57: "🔴 Aucun service en océan",
    50: "⚠️ Ethernet lent (10Mbps)",
    51: "⚠️ Ethernet lent (100Mbps)",
}

# ============================================================
# FONCTIONS UTILITAIRES
# ============================================================

def get_telemetry_data() -> Optional[Dict]:
    """
    Récupère les données depuis l'endpoint Starlink (proxy local).
    POST avec body JSON — conforme à l'API Starlink v2.
    """
    try:
        payload = {
            "batchSize": 1000,
            "maxLingerMs": 15000,
        }
        response = requests.post(
            STARLINK_ENDPOINT,
            json=payload,
            timeout=30,
        )
        if response.status_code == 200:
            return response.json()
        else:
            logger.error(f"Erreur HTTP {response.status_code}: {response.text}")
            return None
    except Exception as e:
        logger.error(f"Erreur get_telemetry_data: {e}")
        return None


def parse_telemetry_data(data: Dict) -> Dict[str, List[Dict]]:
    """Parse les données brutes en dictionnaires organisés par type."""
    if not data or 'data' not in data:
        return {'user_terminals': [], 'routers': [], 'ip_allocs': []}

    values = data['data'].get('values', [])
    column_names = data['data'].get('columnNamesByDeviceType', {})

    result = {'user_terminals': [], 'routers': [], 'ip_allocs': []}

    for row in values:
        if not row:
            continue
        device_type = row[0]

        if device_type == 'u':
            terminal = {}
            for i, col in enumerate(column_names.get('u', [])):
                terminal[col] = row[i] if i < len(row) else None
            result['user_terminals'].append(terminal)

        elif device_type == 'r':
            router = {}
            for i, col in enumerate(column_names.get('r', [])):
                router[col] = row[i] if i < len(row) else None
            result['routers'].append(router)

        elif device_type == 'i':
            ip_alloc = {}
            for i, col in enumerate(column_names.get('i', [])):
                ip_alloc[col] = row[i] if i < len(row) else None
            result['ip_allocs'].append(ip_alloc)

    return result


def get_latest_data() -> Dict:
    """Récupère et parse les dernières données."""
    raw_data = get_telemetry_data()
    if not raw_data:
        return {}
    parsed_data = parse_telemetry_data(raw_data)
    parsed_data['metadata'] = raw_data.get('metadata', {})
    parsed_data['raw_timestamp'] = datetime.now().isoformat()
    return parsed_data


def get_kit_status(terminal: Dict) -> Dict:
    """Détermine le statut d'un kit."""
    uptime = terminal.get('Uptime', 0)
    signal = terminal.get('SignalQuality', 0)

    if uptime is None:
        uptime = 0
    if signal is None:
        signal = 0

    if uptime <= 0 or signal <= 0:
        return {'online': False, 'status': 'offline', 'uptime_seconds': uptime}
    elif uptime < 300:
        return {'online': True, 'status': 'recently_rebooted', 'uptime_seconds': uptime}
    else:
        return {'online': True, 'status': 'online', 'uptime_seconds': uptime}


# def get_all_kits_status(data: Dict) -> List[Dict]:
#     """Récupère tous les kits avec leur statut."""
#     terminals = data.get('user_terminals', [])
#     routers = data.get('routers', [])

#     routers_by_dish = {r.get('DishId'): r for r in routers if r.get('DishId')}

#     kits = []
#     for terminal in terminals:
#         device_id = terminal.get('DeviceId')
#         if not device_id:
#             continue

#         router = routers_by_dish.get(device_id, {})
#         kit_status = get_kit_status(terminal)

#         # ✅ Correction : ActiveAlert (sans 's') — nom réel dans l'API Starlink
#         alerts = terminal.get('ActiveAlert', []) or []

#         kits.append({
#             'device_id': device_id,
#             'status': kit_status,
#             'signal_quality': terminal.get('SignalQuality', 0),
#             'obstruction_percent': terminal.get('ObstructionPercentTime', 0),
#             'clients_total': router.get('Clients', 0) if router else 0,
#             'alerts': alerts,
#             'software_version': terminal.get('RunningSoftwareVersion', ''),
#             'country': terminal.get('CountryCode', ''),
#             'last_update': datetime.fromtimestamp(
#                 terminal.get('UtcTimestampNs', 0) / 1e9
#             ).isoformat() if terminal.get('UtcTimestampNs') else None
#         })

#     return kits

# def get_all_kits_status(data: Dict) -> List[Dict]:
#     """Récupère tous les kits avec leur statut (UNIQUEMENT la dernière entrée)"""
#     terminals = data.get('user_terminals', [])
#     routers = data.get('routers', [])
    
#     # 1. Grouper les terminaux par DeviceId et garder le plus récent
#     latest_terminals = {}
#     for terminal in terminals:
#         device_id = terminal.get('DeviceId')
#         if not device_id:
#             continue
#         timestamp = terminal.get('UtcTimestampNs', 0)
#         # Garder seulement la dernière entrée (timestamp le plus grand)
#         if device_id not in latest_terminals or timestamp > latest_terminals[device_id]['UtcTimestampNs']:
#             latest_terminals[device_id] = terminal
    
#     # 2. Grouper les routeurs par DishId et garder le plus récent
#     latest_routers = {}
#     for router in routers:
#         dish_id = router.get('DishId')
#         if not dish_id:
#             continue
#         timestamp = router.get('UtcTimestampNs', 0)
#         if dish_id not in latest_routers or timestamp > latest_routers[dish_id]['UtcTimestampNs']:
#             latest_routers[dish_id] = router
    
#     # 3. Construire la liste des kits
#     kits = []
#     for device_id, terminal in latest_terminals.items():
#         router = latest_routers.get(device_id, {})
#         status = get_kit_status(terminal)
        
#         kits.append({
#             'device_id': device_id,
#             'status': status,
#             'signal_quality': terminal.get('SignalQuality', 0),
#             'obstruction_percent': terminal.get('ObstructionPercentTime', 0),
#             'clients_total': router.get('Clients', 0) if router else 0,
#             'alerts': terminal.get('ActiveAlerts', []),
#             'software_version': terminal.get('RunningSoftwareVersion', ''),
#             'country': terminal.get('CountryCode', ''),
#             'last_update': datetime.fromtimestamp(
#                 terminal.get('UtcTimestampNs', 0) / 1e9
#             ).isoformat() if terminal.get('UtcTimestampNs') else None
#         })
    
#     return kits

def get_all_kits_status(data: Dict) -> List[Dict]:
    """Récupère tous les kits avec leur statut (UNIQUEMENT la dernière entrée)"""
    terminals = data.get('user_terminals', [])
    routers = data.get('routers', [])
    
    # 1. Grouper les terminaux par DeviceId et garder le plus récent
    latest_terminals = {}
    for terminal in terminals:
        device_id = terminal.get('DeviceId')
        if not device_id:
            continue
        timestamp = terminal.get('UtcTimestampNs', 0)
        if device_id not in latest_terminals or timestamp > latest_terminals[device_id]['UtcTimestampNs']:
            latest_terminals[device_id] = terminal
    
    # 2. Grouper TOUS les routeurs par DishId (garder le plus récent par routeur)
    #    et additionner les clients si plusieurs routeurs pour un même terminal
    routers_by_dish = {}
    for router in routers:
        dish_id = router.get('DishId')
        if not dish_id:
            continue
        router_id = router.get('DeviceId')
        timestamp = router.get('UtcTimestampNs', 0)
        
        # Garder le plus récent pour chaque routeur
        key = f"{dish_id}_{router_id}"
        if key not in routers_by_dish or timestamp > routers_by_dish[key]['UtcTimestampNs']:
            routers_by_dish[key] = router
    
    # 3. Regrouper les routeurs par DishId et additionner les clients
    aggregated_routers = {}
    for key, router in routers_by_dish.items():
        dish_id = router.get('DishId')
        if dish_id not in aggregated_routers:
            aggregated_routers[dish_id] = {
                'clients': 0,
                'clients_2ghz': 0,
                'clients_5ghz': 0,
                'clients_eth': 0,
                'routers': []
            }
        aggregated_routers[dish_id]['clients'] += router.get('Clients', 0) or 0
        aggregated_routers[dish_id]['clients_2ghz'] += router.get('Clients2Ghz', 0) or 0
        aggregated_routers[dish_id]['clients_5ghz'] += router.get('Clients5Ghz', 0) or 0
        aggregated_routers[dish_id]['clients_eth'] += router.get('ClientsEth', 0) or 0
        aggregated_routers[dish_id]['routers'].append(router.get('DeviceId'))
    
    # 4. Construire la liste des kits
    kits = []
    for device_id, terminal in latest_terminals.items():
        router_data = aggregated_routers.get(device_id, {})
        status = get_kit_status(terminal)
        
        kits.append({
            'device_id': device_id,
            'status': status,
            'signal_quality': terminal.get('SignalQuality', 0),
            'obstruction_percent': terminal.get('ObstructionPercentTime', 0),
            'clients_total': router_data.get('clients', 0),
            'clients_2ghz': router_data.get('clients_2ghz', 0),
            'clients_5ghz': router_data.get('clients_5ghz', 0),
            'clients_eth': router_data.get('clients_eth', 0),
            'routers': router_data.get('routers', []),
            'alerts': terminal.get('ActiveAlerts', []),
            'software_version': terminal.get('RunningSoftwareVersion', ''),
            'country': terminal.get('CountryCode', ''),
            'last_update': datetime.fromtimestamp(
                terminal.get('UtcTimestampNs', 0) / 1e9
            ).isoformat() if terminal.get('UtcTimestampNs') else None
        })
    
    return kits

def get_clients_statistics(data: Dict) -> Dict:
    """Statistiques globales des clients connectés."""
    routers = data.get('routers', [])
    
    # 1. Grouper les routeurs par DeviceId et garder le plus récent
    latest_routers = {}
    for router in routers:
        device_id = router.get('DeviceId')
        if not device_id:
            continue
        timestamp = router.get('UtcTimestampNs', 0)
        if device_id not in latest_routers or timestamp > latest_routers[device_id]['UtcTimestampNs']:
            latest_routers[device_id] = router
    
    # 2. Grouper par DishId et additionner les clients (si plusieurs routeurs pour un terminal)
    aggregated_routers = {}
    for device_id, router in latest_routers.items():
        dish_id = router.get('DishId')
        if not dish_id:
            continue
        
        if dish_id not in aggregated_routers:
            aggregated_routers[dish_id] = {
                'total_clients': 0,
                'clients_2ghz': 0,
                'clients_5ghz': 0,
                'clients_eth': 0,
                'routers': []
            }
        
        aggregated_routers[dish_id]['total_clients'] += router.get('Clients', 0) or 0
        aggregated_routers[dish_id]['clients_2ghz'] += router.get('Clients2Ghz', 0) or 0
        aggregated_routers[dish_id]['clients_5ghz'] += router.get('Clients5Ghz', 0) or 0
        aggregated_routers[dish_id]['clients_eth'] += router.get('ClientsEth', 0) or 0
        aggregated_routers[dish_id]['routers'].append(device_id)
    
    # 3. Construire la liste des données clients par terminal
    clients_data = []
    for dish_id, data in aggregated_routers.items():
        clients_data.append({
            'dish_id': dish_id,
            'total_clients': data['total_clients'],
            'clients_2ghz': data['clients_2ghz'],
            'clients_5ghz': data['clients_5ghz'],
            'clients_eth': data['clients_eth'],
            'routers': data['routers']
        })
    
    if not clients_data:
        return {
            'total_clients': 0,
            'avg_per_kit': 0,
            'max_per_kit': 0,
            'kits_with_clients': 0,
            'kits_without_clients': 0,
            'distribution': {'0': 0, '1-5': 0, '6-10': 0, '10+': 0}
        }
    
    total = sum(c['total_clients'] for c in clients_data)
    max_clients = max(c['total_clients'] for c in clients_data)
    avg = total / len(clients_data)
    
    distribution = {'0': 0, '1-5': 0, '6-10': 0, '10+': 0}
    for c in clients_data:
        clients = c['total_clients']
        if clients == 0:
            distribution['0'] += 1
        elif clients <= 5:
            distribution['1-5'] += 1
        elif clients <= 10:
            distribution['6-10'] += 1
        else:
            distribution['10+'] += 1
    
    return {
        'total_clients': total,
        'avg_per_kit': round(avg, 1),
        'max_per_kit': max_clients,
        'kits_with_clients': sum(1 for c in clients_data if c['total_clients'] > 0),
        'kits_without_clients': sum(1 for c in clients_data if c['total_clients'] == 0),
        'distribution': distribution,
        'total_kits_with_routers': len(clients_data)
    }
    
    
def get_obstructed_kits(data: Dict, threshold: float = 5) -> List[Dict]:
    """Liste des kits avec obstruction dépassant un seuil."""
    terminals = data.get('user_terminals', [])

    obstructed = []
    for terminal in terminals:
        obstruction = terminal.get('ObstructionPercentTime', 0) or 0
        if obstruction > threshold:
            obstructed.append({
                'device_id': terminal.get('DeviceId'),
                'obstruction_percent': round(obstruction, 2),
                'signal_quality': terminal.get('SignalQuality', 0),
                'latency_ms': terminal.get('PingLatencyMsAvg', 0),
                # ✅ Correction : ActiveAlert sans 's'
                'alerts': terminal.get('ActiveAlert', []) or [],
            })

    obstructed.sort(key=lambda x: x['obstruction_percent'], reverse=True)
    return obstructed


def get_misaligned_kits(data: Dict, threshold: float = 0.7) -> List[Dict]:
    """Liste des kits mal alignés."""
    terminals = data.get('user_terminals', [])

    misaligned = []
    for terminal in terminals:
        signal = terminal.get('SignalQuality', 0) or 0
        if signal < threshold:
            misaligned.append({
                'device_id': terminal.get('DeviceId'),
                'signal_quality': round(signal, 2),
                'latency_ms': terminal.get('PingLatencyMsAvg', 0),
                'packet_loss': terminal.get('PingDropRateAvg', 0),
                'obstruction': terminal.get('ObstructionPercentTime', 0),
                # ✅ Correction : ActiveAlert sans 's'
                'alerts': terminal.get('ActiveAlert', []) or [],
            })

    misaligned.sort(key=lambda x: x['signal_quality'])
    return misaligned


def get_kits_with_alerts(data: Dict) -> List[Dict]:
    """Liste des kits avec alertes actives."""
    terminals = data.get('user_terminals', [])

    kits_with_alerts = []
    for terminal in terminals:
        # ✅ Correction : ActiveAlert sans 's'
        alerts = terminal.get('ActiveAlert', []) or []
        if alerts:
            decoded_alerts = []
            for alert in alerts:
                decoded_alerts.append({
                    'code': alert,
                    'label': ALERT_MAPPING.get(alert, f'Alerte {alert}'),
                    'french': ALERT_FRENCH.get(alert, f'Alerte {alert}')
                })

            kits_with_alerts.append({
                'device_id': terminal.get('DeviceId'),
                'alerts': decoded_alerts,
                'signal_quality': terminal.get('SignalQuality', 0),
                'obstruction': terminal.get('ObstructionPercentTime', 0),
                'uptime': terminal.get('Uptime', 0)
            })

    return kits_with_alerts

def generate_full_report(data: Dict) -> Dict:
    """Génère un rapport complet de tous les kits."""
    terminals = data.get('user_terminals', [])
    routers = data.get('routers', [])
    
    # 1. Grouper les terminaux par DeviceId (garder le plus récent)
    latest_terminals = {}
    for terminal in terminals:
        device_id = terminal.get('DeviceId')
        if not device_id:
            continue
        timestamp = terminal.get('UtcTimestampNs', 0)
        if device_id not in latest_terminals or timestamp > latest_terminals[device_id]['UtcTimestampNs']:
            latest_terminals[device_id] = terminal
    
    # 2. Grouper les routeurs par DishId (garder le plus récent par routeur)
    latest_routers = {}
    for router in routers:
        dish_id = router.get('DishId')
        if not dish_id:
            continue
        router_id = router.get('DeviceId')
        timestamp = router.get('UtcTimestampNs', 0)
        key = f"{dish_id}_{router_id}"
        if key not in latest_routers or timestamp > latest_routers[key]['UtcTimestampNs']:
            latest_routers[key] = router
    
    # 3. Regrouper les routeurs par DishId et additionner les clients
    aggregated_routers = {}
    for key, router in latest_routers.items():
        dish_id = router.get('DishId')
        if dish_id not in aggregated_routers:
            aggregated_routers[dish_id] = {
                'clients': 0,
                'clients_2ghz': 0,
                'clients_5ghz': 0,
                'clients_eth': 0
            }
        aggregated_routers[dish_id]['clients'] += router.get('Clients', 0) or 0
        aggregated_routers[dish_id]['clients_2ghz'] += router.get('Clients2Ghz', 0) or 0
        aggregated_routers[dish_id]['clients_5ghz'] += router.get('Clients5Ghz', 0) or 0
        aggregated_routers[dish_id]['clients_eth'] += router.get('ClientsEth', 0) or 0
    
    # 4. Statistiques
    total_kits = len(latest_terminals)
    online_kits = sum(1 for t in latest_terminals.values() if get_kit_status(t)['online'])
    
    # Obstruction
    obstruction_stats = {'clear': 0, 'moderate': 0, 'severe': 0, 'critical': 0}
    for t in latest_terminals.values():
        obs = t.get('ObstructionPercentTime', 0) or 0
        if obs <= 5:
            obstruction_stats['clear'] += 1
        elif obs <= 10:
            obstruction_stats['moderate'] += 1
        elif obs <= 20:
            obstruction_stats['severe'] += 1
        else:
            obstruction_stats['critical'] += 1
    
    # Signal
    signal_stats = {'good': 0, 'warning': 0, 'critical': 0}
    for t in latest_terminals.values():
        sig = t.get('SignalQuality', 0) or 0
        if sig >= 0.8:
            signal_stats['good'] += 1
        elif sig >= 0.5:
            signal_stats['warning'] += 1
        else:
            signal_stats['critical'] += 1
    
    # Clients (uniquement pour les terminaux en ligne qui ont un routeur)
    total_clients = 0
    kits_with_clients = 0
    for device_id in latest_terminals.keys():
        router_data = aggregated_routers.get(device_id, {})
        clients = router_data.get('clients', 0)
        if clients > 0:
            total_clients += clients
            kits_with_clients += 1
    
    avg_clients = total_clients / kits_with_clients if kits_with_clients > 0 else 0
    
    # Alertes (correction : ActiveAlerts avec "s")
    kits_with_alerts = sum(1 for t in latest_terminals.values() if t.get('ActiveAlerts', []))
    
    return {
        'timestamp': datetime.now().isoformat(),
        'summary': {
            'total_kits': total_kits,
            'online_kits': online_kits,
            'offline_kits': total_kits - online_kits,
            'online_percentage': round((online_kits / total_kits * 100) if total_kits > 0 else 0, 1)
        },
        'obstruction': obstruction_stats,
        'signal': signal_stats,
        'clients': {
            'total': total_clients,
            'average_per_kit': round(avg_clients, 1),
            'kits_with_clients': kits_with_clients
        },
        'alerts': {
            'kits_with_alerts': kits_with_alerts
        }
    }

def generate_daily_report(data: Dict) -> Dict:
    """Génère un rapport journalier simplifié."""
    full_report = generate_full_report(data)

    return {
        'date': datetime.now().date().isoformat(),
        'timestamp': datetime.now().isoformat(),
        'summary': full_report['summary'],
        'clients': full_report['clients'],
        'obstruction': full_report['obstruction'],
        'signal': full_report['signal'],
        'alerts': full_report['alerts'],
        'issues': {
            'kits_with_alerts': full_report['alerts']['kits_with_alerts'],
            'kits_with_obstruction': (
                full_report['obstruction']['moderate'] +
                full_report['obstruction']['severe'] +
                full_report['obstruction']['critical']
            ),
            'kits_offline': full_report['summary']['offline_kits']
        }
    }


def export_to_csv(data: Dict) -> str:
    """Exporte les données au format CSV."""
    import csv
    from io import StringIO

    output = StringIO()
    writer = csv.writer(output)

    writer.writerow([
        'Device ID', 'Status', 'Uptime (s)', 'Signal Quality', 'Downlink (Mbps)',
        'Uplink (Mbps)', 'Latency (ms)', 'Packet Loss (%)', 'Obstruction (%)',
        'Clients', 'Software Version', 'Country', 'Alerts', 'Timestamp'
    ])

    terminals = data.get('user_terminals', [])
    routers = data.get('routers', [])
    routers_by_dish = {r.get('DishId'): r for r in routers if r.get('DishId')}

    for terminal in terminals:
        device_id = terminal.get('DeviceId')
        router = routers_by_dish.get(device_id, {})
        kit_status = get_kit_status(terminal)

        # ✅ Correction : ActiveAlert sans 's'
        alerts = terminal.get('ActiveAlert', []) or []

        writer.writerow([
            device_id,
            kit_status['status'],
            terminal.get('Uptime', 0),
            terminal.get('SignalQuality', 0),
            round(terminal.get('DownlinkThroughput', 0) or 0, 2),
            round(terminal.get('UplinkThroughput', 0) or 0, 2),
            terminal.get('PingLatencyMsAvg', 0),
            round((terminal.get('PingDropRateAvg', 0) or 0) * 100, 2),
            round(terminal.get('ObstructionPercentTime', 0) or 0, 2),
            router.get('Clients', 0) if router else 0,
            terminal.get('RunningSoftwareVersion', ''),
            terminal.get('CountryCode', ''),
            ','.join(str(a) for a in alerts),
            datetime.fromtimestamp(
                terminal.get('UtcTimestampNs', 0) / 1e9
            ).isoformat() if terminal.get('UtcTimestampNs') else ''
        ])

    return output.getvalue()


# ============================================================
# CLASSE PRINCIPALE STARLINK API
# ============================================================

class StarlinkAPI:
    """Classe principale pour interagir avec l'API Starlink."""

    def __init__(self, endpoint: str = STARLINK_ENDPOINT):
        self.endpoint = endpoint
        self._data = None

    def fetch(self) -> Dict:
        """Récupère les dernières données."""
        self._data = get_latest_data()
        return self._data

    def get_kits(self) -> List[Dict]:
        if not self._data:
            self.fetch()
        return get_all_kits_status(self._data)

    def get_online_kits(self) -> List[Dict]:
        return [k for k in self.get_kits() if k['status']['online']]

    def get_offline_kits(self) -> List[Dict]:
        return [k for k in self.get_kits() if not k['status']['online']]

    def get_clients(self) -> Dict:
        if not self._data:
            self.fetch()
        return get_clients_statistics(self._data)

    def get_obstructed_kits(self, threshold: float = 5) -> List[Dict]:
        if not self._data:
            self.fetch()
        return get_obstructed_kits(self._data, threshold)

    def get_misaligned_kits(self, threshold: float = 0.7) -> List[Dict]:
        if not self._data:
            self.fetch()
        return get_misaligned_kits(self._data, threshold)

    def get_kits_with_alerts(self) -> List[Dict]:
        if not self._data:
            self.fetch()
        return get_kits_with_alerts(self._data)

    def get_report(self) -> Dict:
        if not self._data:
            self.fetch()
        return generate_full_report(self._data)

    def get_daily_report(self) -> Dict:
        if not self._data:
            self.fetch()
        return generate_daily_report(self._data)

    def export_csv(self) -> str:
        if not self._data:
            self.fetch()
        return export_to_csv(self._data)

    def refresh(self):
        self._data = None
        self.fetch()


# ============================================================
# 1. ENDPOINT DONNÉES BRUTES
# ============================================================

class TelemetryStreamView(APIView):
    """POST /telemetry/stream/ - Données brutes"""

    def get(self, request):
        data = get_telemetry_data()
        if data:
            return Response(data)
        return Response({"error": "Erreur de récupération"}, status=500)


# ============================================================
# 2. KITS
# ============================================================
class KitsListView(APIView):
    """GET /api/telemetry-stream/kits/"""

    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()

        if not data:
            return Response({"error": "Données non disponibles"}, status=500)

        kits = api.get_kits()

        device_id    = request.query_params.get('device_id')
        search       = request.query_params.get('search')
        status_filter= request.query_params.get('status')
        obstruction_gt = request.query_params.get('obstruction__gt')
        obstruction_lt = request.query_params.get('obstruction__lt')
        signal_gt    = request.query_params.get('signal__gt')
        signal_lt    = request.query_params.get('signal__lt')
        clients_gt   = request.query_params.get('clients__gt')
        clients_lt   = request.query_params.get('clients__lt')
        country      = request.query_params.get('country')
        software     = request.query_params.get('software')
        has_alerts   = request.query_params.get('has_alerts')
        alert_code   = request.query_params.get('alert_code')
        uptime_gt    = request.query_params.get('uptime__gt')
        limit        = request.query_params.get('limit')
        sort_by      = request.query_params.get('sort_by', 'device_id')
        sort_order   = request.query_params.get('sort_order', 'asc')

        if device_id:
            kits = [k for k in kits if k['device_id'] == device_id]
        if search:
            kits = [k for k in kits if search.lower() in k['device_id'].lower()]
        if status_filter:
            if status_filter.lower() == 'online':
                kits = [k for k in kits if k['status']['online']]
            elif status_filter.lower() == 'offline':
                kits = [k for k in kits if not k['status']['online']]
        if obstruction_gt:
            kits = [k for k in kits if (k['obstruction_percent'] or 0) > float(obstruction_gt)]
        if obstruction_lt:
            kits = [k for k in kits if (k['obstruction_percent'] or 0) < float(obstruction_lt)]
        if signal_gt:
            kits = [k for k in kits if (k['signal_quality'] or 0) > float(signal_gt)]
        if signal_lt:
            kits = [k for k in kits if (k['signal_quality'] or 0) < float(signal_lt)]
        if clients_gt:
            kits = [k for k in kits if (k['clients_total'] or 0) > int(clients_gt)]
        if clients_lt:
            kits = [k for k in kits if (k['clients_total'] or 0) < int(clients_lt)]
        if country:
            kits = [k for k in kits if country.upper() in (k['country'] or '').upper()]
        if software:
            kits = [k for k in kits if software.lower() in (k['software_version'] or '').lower()]
        if has_alerts:
            if has_alerts.lower() == 'true':
                kits = [k for k in kits if k['alerts']]
            elif has_alerts.lower() == 'false':
                kits = [k for k in kits if not k['alerts']]
        if alert_code:
            kits = [k for k in kits if int(alert_code) in k['alerts']]
        if uptime_gt:
            kits = [k for k in kits if k['status'].get('uptime_seconds', 0) > int(uptime_gt)]
        if limit:
            kits = kits[:int(limit)]

        reverse = sort_order.lower() == 'desc'
        if sort_by in ['device_id', 'signal_quality', 'obstruction_percent', 'clients_total']:
            kits.sort(key=lambda k: k.get(sort_by) or 0, reverse=reverse)
        elif sort_by == 'uptime':
            kits.sort(key=lambda k: k['status'].get('uptime_seconds', 0), reverse=reverse)
        elif sort_by == 'status':
            kits.sort(key=lambda k: k['status'].get('online', False), reverse=reverse)

        online = sum(1 for k in kits if k['status']['online'])
        total_clients = sum(k.get('clients_total', 0) or 0 for k in kits)

        return Response({
            'timestamp': datetime.now().isoformat(),
            'filters': {
                'applied': bool(device_id or search or status_filter or obstruction_gt or
                                obstruction_lt or signal_gt or signal_lt or clients_gt or
                                clients_lt or country or software or has_alerts or
                                alert_code or uptime_gt),
                'device_id': device_id,
                'search': search,
                'status': status_filter,
                'obstruction__gt': obstruction_gt,
                'obstruction__lt': obstruction_lt,
                'signal__gt': signal_gt,
                'signal__lt': signal_lt,
                'clients__gt': clients_gt,
                'clients__lt': clients_lt,
                'country': country,
                'software': software,
                'has_alerts': has_alerts,
                'alert_code': alert_code,
                'uptime__gt': uptime_gt,
                'limit': limit,
                'sort_by': sort_by,
                'sort_order': sort_order,
            },
            'total_kits': len(kits),
            'online_kits': online,
            'offline_kits': len(kits) - online,
            'online_percentage': round((online / len(kits) * 100) if kits else 0, 1),
            'total_clients': total_clients,
            'kits': kits,
        })


class KitsStatsView(APIView):
    """GET /api/telemetry-stream/kits/stats/"""

    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)
        report = api.get_report()
        return Response({
            'timestamp': datetime.now().isoformat(),
            'summary': report['summary'],
            'obstruction': report['obstruction'],
            'signal': report['signal'],
            'clients': report['clients'],
            'alerts': report['alerts'],
        })


class OnlineKitsView(APIView):
    """GET /api/telemetry-stream/kits/online/"""

    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)
        
        # Récupérer tous les kits
        kits = api.get_kits()
        
        # Filtrer les kits en ligne
        online_kits = [k for k in kits if k['status']['online']]
        
        # Vérifier si un device_id spécifique est demandé
        device_id = request.query_params.get('device_id')
        
        if device_id:
            # Vérifier si le device_id est en ligne
            is_online = any(k['device_id'] == device_id and k['status']['online'] for k in kits)
            
            return Response({
                'device_id': device_id,
                'online': is_online,
                'status': 'online' if is_online else 'offline'
            })
        
        # Sinon, retourner la liste complète des kits en ligne
        return Response({
            'count': len(online_kits),
            'online_kits': [k['device_id'] for k in online_kits]
        })

class OfflineKitsView(APIView):
    """GET /api/telemetry-stream/kits/offline/"""

    def get(self, request):
        api = StarlinkAPI()
        offline = api.get_offline_kits()
        return Response({'count': len(offline), 'offline_kits': [k['device_id'] for k in offline]})


class KitsWithAlertsView(APIView):
    """GET /api/telemetry-stream/kits/alerts/"""

    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)
        kits_with_alerts = api.get_kits_with_alerts()
        return Response({'count': len(kits_with_alerts), 'kits': kits_with_alerts})


# class ObstructedKitsView(APIView):
#     """GET /api/telemetry-stream/kits/obstructed/"""

#     def get(self, request):
#         threshold = float(request.query_params.get('threshold', 5))
#         api = StarlinkAPI()
#         data = api.fetch()
#         if not data:
#             return Response({"error": "Données non disponibles"}, status=500)
#         obstructed = api.get_obstructed_kits(threshold)
#         return Response({'threshold': threshold, 'count': len(obstructed), 'kits': obstructed})
class ObstructedKitsView(APIView):
    """GET /api/telemetry-stream/kits/obstructed/"""

    def get(self, request):
        threshold = float(request.query_params.get('threshold', 5))
        device_id = request.query_params.get('device_id')
        
        api = StarlinkAPI()
        data = api.fetch()
        
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)
        
        # Récupérer tous les terminaux
        terminals = data.get('user_terminals', [])
        
        # Si un device_id est spécifié
        if device_id:
            # Vérifier si le device_id existe
            terminal = next((t for t in terminals if t.get('DeviceId') == device_id), None)
            
            if not terminal:
                return Response({
                    'device_id': device_id,
                    'exists': False,
                    'online': False,
                    'is_obstructed': None,
                    'obstruction_percent': None,
                    'threshold': threshold,
                    'status': 'not_found',
                    'message': f"Le kit {device_id} n'existe pas ou n'est pas dans les données"
                }, status=404)
            
            # Vérifier si le terminal est en ligne
            uptime = terminal.get('Uptime', 0) or 0
            signal = terminal.get('SignalQuality', 0) or 0
            is_online = uptime > 0 and signal > 0
            
            if not is_online:
                return Response({
                    'device_id': device_id,
                    'exists': True,
                    'online': False,
                    'is_obstructed': None,
                    'obstruction_percent': None,
                    'uptime_seconds': uptime,
                    'threshold': threshold,
                    'status': 'offline',
                    'message': f"Le kit {device_id} est hors ligne (uptime: {uptime}s)"
                })
            
            # Le kit est en ligne, vérifier l'obstruction
            obstruction = terminal.get('ObstructionPercentTime', 0) or 0
            is_obstructed = obstruction > threshold
            
            # Niveau d'obstruction
            if obstruction == 0:
                level = 'clear'
                label = '✅ Aucune obstruction'
            elif obstruction <= 1:
                level = 'excellent'
                label = '✅ Excellent'
            elif obstruction <= 5:
                level = 'good'
                label = '🟢 Bon'
            elif obstruction <= 10:
                level = 'moderate'
                label = '🟠 Modéré'
            elif obstruction <= 20:
                level = 'severe'
                label = '🔴 Sévère'
            else:
                level = 'critical'
                label = '🚨 Critique'
            
            return Response({
                'device_id': device_id,
                'exists': True,
                'online': True,
                'is_obstructed': is_obstructed,
                'obstruction_percent': round(obstruction, 2),
                'obstruction_level': level,
                'obstruction_label': label,
                'threshold': threshold,
                'status': 'obstructed' if is_obstructed else 'clear',
                'message': f"Kit {'obstrué' if is_obstructed else 'clair'} (obstruction: {round(obstruction, 2)}%)"
            })
        
        # Sinon, retourner la liste complète des kits obstrués
        obstructed = api.get_obstructed_kits(threshold)
        
        # Statistiques supplémentaires
        total_kits = len(terminals)
        online_kits = sum(1 for t in terminals if (t.get('Uptime', 0) or 0) > 0 and (t.get('SignalQuality', 0) or 0) > 0)
        
        # Niveaux d'obstruction
        obstruction_levels = {'clear': 0, 'excellent': 0, 'good': 0, 'moderate': 0, 'severe': 0, 'critical': 0}
        for t in terminals:
            obs = t.get('ObstructionPercentTime', 0) or 0
            if obs == 0:
                obstruction_levels['clear'] += 1
            elif obs <= 1:
                obstruction_levels['excellent'] += 1
            elif obs <= 5:
                obstruction_levels['good'] += 1
            elif obs <= 10:
                obstruction_levels['moderate'] += 1
            elif obs <= 20:
                obstruction_levels['severe'] += 1
            else:
                obstruction_levels['critical'] += 1
        
        return Response({
            'threshold': threshold,
            'total_kits': total_kits,
            'online_kits': online_kits,
            'count': len(obstructed),
            'obstruction_levels': obstruction_levels,
            'kits': obstructed
        })

# class MisalignedKitsView(APIView):
#     """GET /api/telemetry-stream/kits/misaligned/"""

#     def get(self, request):
#         threshold = float(request.query_params.get('threshold', 0.7))
#         api = StarlinkAPI()
#         data = api.fetch()
#         if not data:
#             return Response({"error": "Données non disponibles"}, status=500)
#         misaligned = api.get_misaligned_kits(threshold)
#         return Response({'threshold': threshold, 'count': len(misaligned), 'kits': misaligned})

class MisalignedKitsView(APIView):
    """GET /api/telemetry-stream/kits/misaligned/"""

    def get(self, request):
        threshold = float(request.query_params.get('threshold', 0.7))
        device_id = request.query_params.get('device_id')
        
        api = StarlinkAPI()
        data = api.fetch()
        
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)
        
        # Récupérer tous les terminaux
        terminals = data.get('user_terminals', [])
        
        # Si un device_id est spécifié
        if device_id:
            # Vérifier si le device_id existe dans les données
            terminal = next((t for t in terminals if t.get('DeviceId') == device_id), None)
            
            if not terminal:
                return Response({
                    'device_id': device_id,
                    'exists': False,
                    'online': False,
                    'is_misaligned': None,
                    'signal_quality': None,
                    'threshold': threshold,
                    'status': 'not_found',
                    'message': f"Le kit {device_id} n'existe pas ou n'est pas dans les données"
                }, status=404)
            
            # Vérifier si le terminal est en ligne
            uptime = terminal.get('Uptime', 0) or 0
            signal = terminal.get('SignalQuality', 0) or 0
            is_online = uptime > 0 and signal > 0
            
            if not is_online:
                return Response({
                    'device_id': device_id,
                    'exists': True,
                    'online': False,
                    'is_misaligned': None,
                    'signal_quality': signal,
                    'uptime_seconds': uptime,
                    'threshold': threshold,
                    'status': 'offline',
                    'message': f"Le kit {device_id} est hors ligne (uptime: {uptime}s)"
                })
            
            # Le kit est en ligne, vérifier l'alignement
            is_misaligned = signal < threshold
            
            return Response({
                'device_id': device_id,
                'exists': True,
                'online': True,
                'is_misaligned': is_misaligned,
                'signal_quality': signal,
                'threshold': threshold,
                'status': 'misaligned' if is_misaligned else 'aligned',
                'message': f"Kit {'mal aligné' if is_misaligned else 'bien aligné'} (signal: {signal})"
            })
        
        # Sinon, retourner la liste complète des kits mal alignés
        misaligned = api.get_misaligned_kits(threshold)
        
        # Ajouter des infos supplémentaires
        total_kits = len(terminals)
        online_kits = sum(1 for t in terminals if (t.get('Uptime', 0) or 0) > 0 and (t.get('SignalQuality', 0) or 0) > 0)
        
        return Response({
            'threshold': threshold,
            'total_kits': total_kits,
            'online_kits': online_kits,
            'count': len(misaligned),
            'kits': misaligned
        })
        
        
class KitDetailView(APIView):
    """GET /api/telemetry-stream/kits/<device_id>/"""

    def get(self, request, device_id):
        api = StarlinkAPI()
        data = api.fetch()
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)

        terminals = data.get('user_terminals', [])
        routers   = data.get('routers', [])
        ip_allocs = data.get('ip_allocs', [])

        terminal = next((t for t in terminals if t.get('DeviceId') == device_id), None)
        if not terminal:
            return Response({"error": f"Kit {device_id} non trouvé"}, status=404)

        router   = next((r for r in routers if r.get('DishId') == device_id), {})
        ip_alloc = next((i for i in ip_allocs if i.get('DeviceId') == device_id), {})

        # ✅ Correction : ActiveAlert sans 's'
        alerts = []
        for a in (terminal.get('ActiveAlert', []) or []):
            alerts.append({
                'code': a,
                'label': ALERT_MAPPING.get(a, f'Alerte {a}'),
                'french': ALERT_FRENCH.get(a, f'Alerte {a}'),
            })

        return Response({
            'device_id': device_id,
            'status': get_kit_status(terminal),
            'signal_quality': terminal.get('SignalQuality', 0),
            'performance': {
                'downlink_mbps': round(terminal.get('DownlinkThroughput', 0) or 0, 2),
                'uplink_mbps':   round(terminal.get('UplinkThroughput', 0) or 0, 2),
                'latency_ms':    terminal.get('PingLatencyMsAvg', 0),
                'packet_loss':   terminal.get('PingDropRateAvg', 0),
            },
            'environment': {
                'obstruction_percent':    round(terminal.get('ObstructionPercentTime', 0) or 0, 2),
                'country':                terminal.get('CountryCode', ''),
                'h3_cell':                terminal.get('H3CellId'),
                'in_territorial_waters':  terminal.get('InTerritorialWaters', False),
            },
            'clients': {
                'total':    router.get('Clients', 0),
                '2ghz':     router.get('Clients2Ghz', 0),
                '5ghz':     router.get('Clients5Ghz', 0),
                'ethernet': router.get('ClientsEth', 0),
            } if router else {},
            'network': {
                'ipv4': ip_alloc.get('Ipv4', []),
                'ipv6': ip_alloc.get('Ipv6Ue', []),
            } if ip_alloc else {},
            'software': {
                'version': terminal.get('RunningSoftwareVersion', ''),
                'update_seconds_remaining': terminal.get('SecondsUntilSwupdateRebootPossible', -1),
            },
            'alerts': alerts,
            'last_update': datetime.fromtimestamp(
                terminal.get('UtcTimestampNs', 0) / 1e9
            ).isoformat() if terminal.get('UtcTimestampNs') else None,
        })

# starlink/views.py

# starlink/views.py
# starlink/views.py
class KitDetailView1(APIView):
    """GET /api/telemetry-stream/kits-detail/?device_id=xxx"""

    def get(self, request):
        device_id = request.query_params.get('device_id')
        
        if not device_id:
            return Response({
                "error": "Le paramètre device_id est requis",
                "usage": "/api/telemetry-stream/kits/detail/?device_id=utxxxxxx"
            }, status=status.HTTP_400_BAD_REQUEST)
        
        api = StarlinkAPI()
        data = api.fetch()
        
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)
        
        # ✅ Récupérer tous les kits via la même méthode que OnlineKitsView
        all_kits = api.get_kits()
        
        # Filtrer par device_id
        kit = next((k for k in all_kits if k['device_id'] == device_id), None)
        
        if not kit:
            return Response({
                "device_id": device_id,
                "exists": False,
                "message": f"Le kit {device_id} n'existe pas ou n'est pas en ligne"
            }, status=status.HTTP_404_NOT_FOUND)
        
        # ✅ MAINtenant, au lieu de chercher le terminal dans les données brutes,
        # utilisons directement les données du kit que nous avons déjà !
        # Le kit contient déjà toutes les informations nécessaires
        
        # Récupérer les données brutes pour les détails supplémentaires (routeurs, IP, etc.)
        terminals = data.get('user_terminals', [])
        routers = data.get('routers', [])
        ip_allocs = data.get('ip_allocs', [])
        
        # ✅ Essayer de trouver le terminal, mais ne pas échouer si non trouvé
        terminal = next((t for t in terminals if t.get('DeviceId') == device_id), None)
        
        # Si le terminal est trouvé, utiliser ses données pour les détails
        if terminal:
            uptime = terminal.get('Uptime', 0) or 0
            signal = terminal.get('SignalQuality', 0) or 0
            is_online = uptime > 0 and signal > 0
            obstruction = terminal.get('ObstructionPercentTime', 0) or 0
            downlink = terminal.get('DownlinkThroughput', 0) or 0
            uplink = terminal.get('UplinkThroughput', 0) or 0
            latency = terminal.get('PingLatencyMsAvg', 0)
            packet_loss = terminal.get('PingDropRateAvg', 0)
            software_version = terminal.get('RunningSoftwareVersion', '')
            country = terminal.get('CountryCode', '')
            h3_cell = terminal.get('H3CellId')
            in_territorial_waters = terminal.get('InTerritorialWaters', False)
            alerts_raw = terminal.get('ActiveAlerts', [])
            last_update = datetime.fromtimestamp(
                terminal.get('UtcTimestampNs', 0) / 1e9
            ).isoformat() if terminal.get('UtcTimestampNs') else None
        else:
            # ✅ Utiliser les données du kit comme fallback
            uptime = kit['status'].get('uptime_seconds', 0)
            signal = kit.get('signal_quality', 0)
            is_online = kit['status'].get('online', False)
            obstruction = kit.get('obstruction_percent', 0)
            # Les débits ne sont pas dans kit, donc on les met à 0
            downlink = 0
            uplink = 0
            latency = 0
            packet_loss = 0
            software_version = kit.get('software_version', '')
            country = kit.get('country', '')
            h3_cell = None
            in_territorial_waters = False
            alerts_raw = kit.get('alerts', [])
            last_update = kit.get('last_update')
        
        # ✅ CORRECTION : Grouper les routeurs par DishId et additionner les clients
        routers_by_dish = {}
        for router in routers:
            dish_id = router.get('DishId')
            if not dish_id:
                continue
            router_id = router.get('DeviceId')
            timestamp = router.get('UtcTimestampNs', 0)
            
            key = f"{dish_id}_{router_id}"
            if key not in routers_by_dish or timestamp > routers_by_dish[key]['UtcTimestampNs']:
                routers_by_dish[key] = router
        
        aggregated_routers = {}
        for key, router in routers_by_dish.items():
            dish_id = router.get('DishId')
            if dish_id not in aggregated_routers:
                aggregated_routers[dish_id] = {
                    'clients': 0,
                    'clients_2ghz': 0,
                    'clients_5ghz': 0,
                    'clients_eth': 0,
                    'routers': []
                }
            
            aggregated_routers[dish_id]['clients'] += router.get('Clients', 0) or 0
            aggregated_routers[dish_id]['clients_2ghz'] += router.get('Clients2Ghz', 0) or 0
            aggregated_routers[dish_id]['clients_5ghz'] += router.get('Clients5Ghz', 0) or 0
            aggregated_routers[dish_id]['clients_eth'] += router.get('ClientsEth', 0) or 0
            aggregated_routers[dish_id]['routers'].append(router.get('DeviceId'))
        
        router_data = aggregated_routers.get(device_id, {})
        total_clients = router_data.get('clients', 0)
        clients_2ghz = router_data.get('clients_2ghz', 0)
        clients_5ghz = router_data.get('clients_5ghz', 0)
        clients_eth = router_data.get('clients_eth', 0)
        router_ids = router_data.get('routers', [])
        
        # Trouver les allocations IP
        ip_alloc = next((i for i in ip_allocs if i.get('DeviceId', '').replace('ip-', '') == device_id), {})
        
        # Déterminer l'alignement
        if signal >= 0.8:
            alignment_status = "good"
            alignment_label = "✅ Bien aligné"
        elif signal >= 0.5:
            alignment_status = "warning"
            alignment_label = "⚠️ Alignement moyen"
        else:
            alignment_status = "critical"
            alignment_label = "🔴 Mal aligné - Réorientation nécessaire"
        
        # Déterminer l'obstruction
        if obstruction == 0:
            obstruction_status = "clear"
            obstruction_label = "✅ Aucune obstruction"
        elif obstruction <= 1:
            obstruction_status = "excellent"
            obstruction_label = "✅ Excellent"
        elif obstruction <= 5:
            obstruction_status = "good"
            obstruction_label = "🟢 Bon"
        elif obstruction <= 10:
            obstruction_status = "moderate"
            obstruction_label = "🟠 Modéré"
        elif obstruction <= 20:
            obstruction_status = "severe"
            obstruction_label = "🔴 Sévère"
        else:
            obstruction_status = "critical"
            obstruction_label = "🚨 Critique"
        
        # Déterminer la qualité des débits (si disponibles)
        if downlink >= 10:
            downlink_quality = "excellent"
            downlink_label = "✅ Excellent (>10 Mbps)"
        elif downlink >= 5:
            downlink_quality = "good"
            downlink_label = "🟢 Bon (5-10 Mbps)"
        elif downlink >= 1:
            downlink_quality = "moderate"
            downlink_label = "🟠 Moyen (1-5 Mbps)"
        else:
            downlink_quality = "poor"
            downlink_label = "🔴 Faible (<1 Mbps)"
        
        if uplink >= 2:
            uplink_quality = "excellent"
            uplink_label = "✅ Excellent (>2 Mbps)"
        elif uplink >= 1:
            uplink_quality = "good"
            uplink_label = "🟢 Bon (1-2 Mbps)"
        elif uplink >= 0.5:
            uplink_quality = "moderate"
            uplink_label = "🟠 Moyen (0.5-1 Mbps)"
        else:
            uplink_quality = "poor"
            uplink_label = "🔴 Faible (<0.5 Mbps)"
        
        # Décoder les alertes
        alert_mapping = {
            55: "Ligne de service inactive",
            66: "Obstruction élevée",
            97: "Dépassement de quota",
            63: "Impossible de s'aligner",
            53: "Moteur d'orientation bloqué",
            54: "Mât non vertical",
            52: "Surchauffe alimentation",
            80: "Arrêt thermique",
            81: "Limitation thermique",
            82: "Mise à jour en attente",
            60: "Déplacement trop rapide",
            61: "Déconnexion d'alimentation",
            56: "Trop loin de l'adresse de service",
            57: "Aucun service en océan"
        }
        
        alerts = []
        for code in alerts_raw:
            alerts.append({
                "code": code,
                "label": alert_mapping.get(code, f"Alerte {code}")
            })
        
        # ✅ Construire la réponse complète
        return Response({
            "device_id": device_id,
            "exists": True,
            "status": {
                "online": is_online,
                "status": "online" if is_online else "offline",
                "uptime_seconds": uptime,
                "uptime_hours": round(uptime / 3600, 1),
                "uptime_days": round(uptime / 86400, 1),
                "last_update": last_update
            },
            "signal": {
                "quality": signal,
                "status": alignment_status,
                "label": alignment_label,
                "latency_ms": latency,
                "packet_loss": packet_loss
            },
            "alignment": {
                "status": alignment_status,
                "label": alignment_label,
                "signal_quality": signal,
                "threshold": 0.7
            },
            "obstruction": {
                "percent": round(obstruction, 2),
                "status": obstruction_status,
                "label": obstruction_label
            },
            "throughput": {
                "downlink": {
                    "mbps": round(downlink, 2),
                    "status": downlink_quality,
                    "label": downlink_label
                },
                "uplink": {
                    "mbps": round(uplink, 2),
                    "status": uplink_quality,
                    "label": uplink_label
                }
            },
            "performance": {
                "downlink_mbps": round(downlink, 2),
                "uplink_mbps": round(uplink, 2),
                "latency_ms": latency,
                "packet_loss": packet_loss
            },
            "clients": {
                "total": total_clients,
                "wifi_2ghz": clients_2ghz,
                "wifi_5ghz": clients_5ghz,
                "ethernet": clients_eth,
                "routers": router_ids
            },
            "network": {
                "ipv4": ip_alloc.get('Ipv4', []),
                "ipv6_ue": ip_alloc.get('Ipv6Ue', []),
                "ipv6_cpe": ip_alloc.get('Ipv6Cpe', [])
            },
            "software": {
                "version": software_version,
                "update_seconds_remaining": terminal.get('SecondsUntilSwupdateRebootPossible', -1) if terminal else -1
            },
            "location": {
                "country": country,
                "h3_cell": h3_cell,
                "in_territorial_waters": in_territorial_waters
            },
            "alerts": alerts,
            "has_alerts": len(alerts) > 0
        })


# class KitDetailView1(APIView):
#     """GET /api/telemetry-stream/kits-detail/?device_id=xxx"""

#     def get(self, request):
#         # Récupérer device_id depuis les paramètres GET
#         device_id = request.query_params.get('device_id')
        
#         if not device_id:
#             return Response({
#                 "error": "Le paramètre device_id est requis",
#                 "usage": "/api/telemetry-stream/kits-detail/?device_id=utxxxxxx"
#             }, status=status.HTTP_400_BAD_REQUEST)
        
#         api = StarlinkAPI()
#         data = api.fetch()
        
#         if not data:
#             return Response({"error": "Données non disponibles"}, status=500)
        
#         terminals = data.get('user_terminals', [])
#         routers = data.get('routers', [])
#         ip_allocs = data.get('ip_allocs', [])
        
#         # 1. Trouver le terminal
#         terminal = next((t for t in terminals if t.get('DeviceId') == device_id), None)
        
#         if not terminal:
#             return Response({
#                 "device_id": device_id,
#                 "exists": False,
#                 "message": f"Le kit {device_id} n'existe pas ou n'est pas en ligne"
#             }, status=status.HTTP_404_NOT_FOUND)
        
#         # 2. Vérifier si en ligne
#         uptime = terminal.get('Uptime', 0) or 0
#         signal = terminal.get('SignalQuality', 0) or 0
#         is_online = uptime > 0 and signal > 0
        
#         # 3. ✅ CORRECTION : Grouper les routeurs par DishId et additionner les clients
#         #    (comme dans KitsListView)
#         routers_by_dish = {}
#         for router in routers:
#             dish_id = router.get('DishId')
#             if not dish_id:
#                 continue
#             router_id = router.get('DeviceId')
#             timestamp = router.get('UtcTimestampNs', 0)
            
#             # Garder le plus récent pour chaque routeur
#             key = f"{dish_id}_{router_id}"
#             if key not in routers_by_dish or timestamp > routers_by_dish[key]['UtcTimestampNs']:
#                 routers_by_dish[key] = router
        
#         # 4. ✅ CORRECTION : Regrouper par DishId et additionner les clients
#         aggregated_routers = {}
#         for key, router in routers_by_dish.items():
#             dish_id = router.get('DishId')
#             if dish_id not in aggregated_routers:
#                 aggregated_routers[dish_id] = {
#                     'clients': 0,
#                     'clients_2ghz': 0,
#                     'clients_5ghz': 0,
#                     'clients_eth': 0,
#                     'routers': []
#                 }
            
#             aggregated_routers[dish_id]['clients'] += router.get('Clients', 0) or 0
#             aggregated_routers[dish_id]['clients_2ghz'] += router.get('Clients2Ghz', 0) or 0
#             aggregated_routers[dish_id]['clients_5ghz'] += router.get('Clients5Ghz', 0) or 0
#             aggregated_routers[dish_id]['clients_eth'] += router.get('ClientsEth', 0) or 0
#             aggregated_routers[dish_id]['routers'].append(router.get('DeviceId'))
        
#         # 5. Récupérer les données du routeur associé
#         router_data = aggregated_routers.get(device_id, {})
#         total_clients = router_data.get('clients', 0)
#         clients_2ghz = router_data.get('clients_2ghz', 0)
#         clients_5ghz = router_data.get('clients_5ghz', 0)
#         clients_eth = router_data.get('clients_eth', 0)
#         router_ids = router_data.get('routers', [])
        
#         # 6. Trouver les allocations IP
#         ip_alloc = next((i for i in ip_allocs if i.get('DeviceId', '').replace('ip-', '') == device_id), {})
        
#         # 7. Déterminer l'alignement
#         if signal >= 0.8:
#             alignment_status = "good"
#             alignment_label = "✅ Bien aligné"
#         elif signal >= 0.5:
#             alignment_status = "warning"
#             alignment_label = "⚠️ Alignement moyen"
#         else:
#             alignment_status = "critical"
#             alignment_label = "🔴 Mal aligné - Réorientation nécessaire"
        
#         # 8. Déterminer l'obstruction
#         obstruction = terminal.get('ObstructionPercentTime', 0) or 0
#         if obstruction == 0:
#             obstruction_status = "clear"
#             obstruction_label = "✅ Aucune obstruction"
#         elif obstruction <= 1:
#             obstruction_status = "excellent"
#             obstruction_label = "✅ Excellent"
#         elif obstruction <= 5:
#             obstruction_status = "good"
#             obstruction_label = "🟢 Bon"
#         elif obstruction <= 10:
#             obstruction_status = "moderate"
#             obstruction_label = "🟠 Modéré"
#         elif obstruction <= 20:
#             obstruction_status = "severe"
#             obstruction_label = "🔴 Sévère"
#         else:
#             obstruction_status = "critical"
#             obstruction_label = "🚨 Critique"
        
#         # 9. Récupérer les débits
#         downlink = terminal.get('DownlinkThroughput', 0) or 0
#         uplink = terminal.get('UplinkThroughput', 0) or 0
        
#         # 10. Déterminer la qualité des débits
#         if downlink >= 10:
#             downlink_quality = "excellent"
#             downlink_label = "✅ Excellent (>10 Mbps)"
#         elif downlink >= 5:
#             downlink_quality = "good"
#             downlink_label = "🟢 Bon (5-10 Mbps)"
#         elif downlink >= 1:
#             downlink_quality = "moderate"
#             downlink_label = "🟠 Moyen (1-5 Mbps)"
#         else:
#             downlink_quality = "poor"
#             downlink_label = "🔴 Faible (<1 Mbps)"
        
#         if uplink >= 2:
#             uplink_quality = "excellent"
#             uplink_label = "✅ Excellent (>2 Mbps)"
#         elif uplink >= 1:
#             uplink_quality = "good"
#             uplink_label = "🟢 Bon (1-2 Mbps)"
#         elif uplink >= 0.5:
#             uplink_quality = "moderate"
#             uplink_label = "🟠 Moyen (0.5-1 Mbps)"
#         else:
#             uplink_quality = "poor"
#             uplink_label = "🔴 Faible (<0.5 Mbps)"
        
#         # 11. Décoder les alertes
#         alert_mapping = {
#             55: "Ligne de service inactive",
#             66: "Obstruction élevée",
#             97: "Dépassement de quota",
#             63: "Impossible de s'aligner",
#             53: "Moteur d'orientation bloqué",
#             54: "Mât non vertical",
#             52: "Surchauffe alimentation",
#             80: "Arrêt thermique",
#             81: "Limitation thermique",
#             82: "Mise à jour en attente",
#             60: "Déplacement trop rapide",
#             61: "Déconnexion d'alimentation",
#             56: "Trop loin de l'adresse de service",
#             57: "Aucun service en océan"
#         }
        
#         alerts = []
#         for code in terminal.get('ActiveAlerts', []):
#             alerts.append({
#                 "code": code,
#                 "label": alert_mapping.get(code, f"Alerte {code}")
#             })
        
#         # 12. Construire la réponse complète
#         return Response({
#             "device_id": device_id,
#             "exists": True,
#             "status": {
#                 "online": is_online,
#                 "status": "online" if is_online else "offline",
#                 "uptime_seconds": uptime,
#                 "uptime_hours": round(uptime / 3600, 1),
#                 "uptime_days": round(uptime / 86400, 1),
#                 "last_update": datetime.fromtimestamp(
#                     terminal.get('UtcTimestampNs', 0) / 1e9
#                 ).isoformat() if terminal.get('UtcTimestampNs') else None
#             },
#             "signal": {
#                 "quality": signal,
#                 "status": alignment_status,
#                 "label": alignment_label,
#                 "latency_ms": terminal.get('PingLatencyMsAvg', 0),
#                 "packet_loss": terminal.get('PingDropRateAvg', 0)
#             },
#             "alignment": {
#                 "status": alignment_status,
#                 "label": alignment_label,
#                 "signal_quality": signal,
#                 "threshold": 0.7
#             },
#             "obstruction": {
#                 "percent": round(obstruction, 2),
#                 "status": obstruction_status,
#                 "label": obstruction_label
#             },
#             "throughput": {
#                 "downlink": {
#                     "mbps": round(downlink, 2),
#                     "status": downlink_quality,
#                     "label": downlink_label
#                 },
#                 "uplink": {
#                     "mbps": round(uplink, 2),
#                     "status": uplink_quality,
#                     "label": uplink_label
#                 }
#             },
#             "performance": {
#                 "downlink_mbps": round(downlink, 2),
#                 "uplink_mbps": round(uplink, 2),
#                 "latency_ms": terminal.get('PingLatencyMsAvg', 0),
#                 "packet_loss": terminal.get('PingDropRateAvg', 0)
#             },
#             "clients": {
#                 "total": total_clients,
#                 "wifi_2ghz": clients_2ghz,
#                 "wifi_5ghz": clients_5ghz,
#                 "ethernet": clients_eth,
#                 "routers": router_ids
#             },
#             "network": {
#                 "ipv4": ip_alloc.get('Ipv4', []),
#                 "ipv6_ue": ip_alloc.get('Ipv6Ue', []),
#                 "ipv6_cpe": ip_alloc.get('Ipv6Cpe', [])
#             },
#             "software": {
#                 "version": terminal.get('RunningSoftwareVersion', ''),
#                 "update_seconds_remaining": terminal.get('SecondsUntilSwupdateRebootPossible', -1)
#             },
#             "location": {
#                 "country": terminal.get('CountryCode', ''),
#                 "h3_cell": terminal.get('H3CellId'),
#                 "in_territorial_waters": terminal.get('InTerritorialWaters', False)
#             },
#             "alerts": alerts,
#             "has_alerts": len(alerts) > 0
#         })



# ============================================================
# 3. CLIENTS
# ============================================================

class ClientsStatsView(APIView):
    """GET /api/telemetry-stream/clients/"""

    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)
        return Response({'timestamp': datetime.now().isoformat(), 'clients': api.get_clients()})

class ClientsPerKitView(APIView):
    """GET /api/telemetry-stream/clients/per-kit/"""

    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)

        routers = data.get('routers', [])
        
        # 1. Grouper les routeurs par DeviceId et garder le plus récent
        latest_routers = {}
        for router in routers:
            device_id = router.get('DeviceId')
            if not device_id:
                continue
            timestamp = router.get('UtcTimestampNs', 0)
            if device_id not in latest_routers or timestamp > latest_routers[device_id]['UtcTimestampNs']:
                latest_routers[device_id] = router
        
        # 2. Grouper par DishId et additionner les clients (si plusieurs routeurs pour un terminal)
        aggregated_routers = {}
        for device_id, router in latest_routers.items():
            dish_id = router.get('DishId')
            if not dish_id:
                continue
            
            if dish_id not in aggregated_routers:
                aggregated_routers[dish_id] = {
                    'clients': 0,
                    'wifi_2ghz': 0,
                    'wifi_5ghz': 0,
                    'ethernet': 0,
                    'routers': []
                }
            
            aggregated_routers[dish_id]['clients'] += router.get('Clients', 0) or 0
            aggregated_routers[dish_id]['wifi_2ghz'] += router.get('Clients2Ghz', 0) or 0
            aggregated_routers[dish_id]['wifi_5ghz'] += router.get('Clients5Ghz', 0) or 0
            aggregated_routers[dish_id]['ethernet'] += router.get('ClientsEth', 0) or 0
            aggregated_routers[dish_id]['routers'].append(device_id)
        
        # 3. Construire la réponse
        kits_clients = []
        for dish_id, data in aggregated_routers.items():
            kits_clients.append({
                'device_id': dish_id,
                'clients': data['clients'],
                'wifi_2ghz': data['wifi_2ghz'],
                'wifi_5ghz': data['wifi_5ghz'],
                'ethernet': data['ethernet'],
                'routers': data['routers']  # Optionnel : voir combien de routeurs
            })

        kits_clients.sort(key=lambda x: x['clients'], reverse=True)
        
        # Statistiques supplémentaires
        total_clients = sum(k['clients'] for k in kits_clients)
        kits_with_clients = sum(1 for k in kits_clients if k['clients'] > 0)
        
        return Response({
            'count': len(kits_clients),
            'kits_with_clients': kits_with_clients,
            'total_clients': total_clients,
            'kits': kits_clients
        })

class ClientsSummaryView(APIView):
    """GET /api/telemetry-stream/clients/summary/"""

    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)

        routers = data.get('routers', [])
        total      = sum((r.get('Clients', 0) or 0) for r in routers)
        total_2ghz = sum((r.get('Clients2Ghz', 0) or 0) for r in routers)
        total_5ghz = sum((r.get('Clients5Ghz', 0) or 0) for r in routers)
        total_eth  = sum((r.get('ClientsEth', 0) or 0) for r in routers)

        return Response({
            'total_clients': total,
            'breakdown': {
                'wifi_2ghz': total_2ghz,
                'wifi_5ghz': total_5ghz,
                'ethernet':  total_eth,
            },
            'kits_count': len(routers),
        })


# ============================================================
# 4. PERFORMANCE
# ============================================================

class PerformanceView(APIView):
    """GET /api/telemetry-stream/performance/"""

    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)

        terminals = data.get('user_terminals', [])
        if not terminals:
            return Response({"message": "Aucune donnée de performance"})

        downlinks  = [t.get('DownlinkThroughput', 0) or 0 for t in terminals]
        uplinks    = [t.get('UplinkThroughput', 0) or 0 for t in terminals]
        latencies  = [t.get('PingLatencyMsAvg', 0) or 0 for t in terminals]
        signals    = [t.get('SignalQuality', 0) or 0 for t in terminals]

        good = sum(1 for t in terminals
                   if (t.get('DownlinkThroughput', 0) or 0) > 5
                   and (t.get('PingLatencyMsAvg', 0) or 0) < 50)

        return Response({
            'timestamp': datetime.now().isoformat(),
            'averages': {
                'downlink_mbps':  round(sum(downlinks) / len(downlinks), 2),
                'uplink_mbps':    round(sum(uplinks) / len(uplinks), 2),
                'latency_ms':     round(sum(latencies) / len(latencies), 1),
                'signal_quality': round(sum(signals) / len(signals), 2),
            },
            'extremes': {
                'max_downlink_mbps': round(max(downlinks), 2),
                'min_downlink_mbps': round(min(downlinks), 2),
                'max_latency_ms':    round(max(latencies), 1),
                'min_latency_ms':    round(min(latencies), 1),
            },
            'performance_rating': {
                'good':  good,
                'poor':  len(terminals) - good,
                'total': len(terminals),
            },
        })


class PerformanceRankingView(APIView):
    """GET /api/telemetry-stream/performance/ranking/"""

    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)

        terminals = data.get('user_terminals', [])
        ranked = []
        for terminal in terminals:
            downlink = terminal.get('DownlinkThroughput', 0) or 0
            latency  = terminal.get('PingLatencyMsAvg', 0) or 0
            signal   = terminal.get('SignalQuality', 0) or 0

            score = (downlink / 10 * 0.5) + (signal * 0.3) + (max(0, 1 - latency / 100) * 0.2)
            score = min(score, 1.0)

            ranked.append({
                'device_id':      terminal.get('DeviceId'),
                'score':          round(score, 3),
                'downlink_mbps':  round(downlink, 2),
                'latency_ms':     round(latency, 1),
                'signal_quality': round(signal, 2),
                'obstruction':    round(terminal.get('ObstructionPercentTime', 0) or 0, 2),
            })

        ranked.sort(key=lambda x: x['score'], reverse=True)
        return Response({
            'timestamp': datetime.now().isoformat(),
            'total_kits': len(ranked),
            'top_10':    ranked[:10],
            'bottom_10': ranked[-10:] if len(ranked) >= 10 else ranked,
        })


# ============================================================
# 5. OBSTRUCTION
# ============================================================

class ObstructionStatsView(APIView):
    """GET /api/telemetry-stream/obstruction/stats/"""

    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)

        terminals = data.get('user_terminals', [])
        stats = {'clear': 0, 'moderate': 0, 'severe': 0, 'critical': 0}
        total_obs = 0

        for terminal in terminals:
            obs = terminal.get('ObstructionPercentTime', 0) or 0
            total_obs += obs
            if obs <= 5:
                stats['clear'] += 1
            elif obs <= 10:
                stats['moderate'] += 1
            elif obs <= 20:
                stats['severe'] += 1
            else:
                stats['critical'] += 1

        return Response({
            'timestamp': datetime.now().isoformat(),
            'total_kits': len(terminals),
            'stats': stats,
            'average': round(total_obs / len(terminals), 2) if terminals else 0,
            'kits_with_obstruction': stats['moderate'] + stats['severe'] + stats['critical'],
        })


# ============================================================
# 6. ALIGNEMENT
# ============================================================

class AlignmentStatsView(APIView):
    """GET /api/telemetry-stream/alignment/stats/"""

    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)

        terminals = data.get('user_terminals', [])
        stats = {'good': 0, 'warning': 0, 'critical': 0}

        for terminal in terminals:
            signal = terminal.get('SignalQuality', 0) or 0
            if signal >= 0.8:
                stats['good'] += 1
            elif signal >= 0.5:
                stats['warning'] += 1
            else:
                stats['critical'] += 1

        return Response({
            'timestamp': datetime.now().isoformat(),
            'total_kits': len(terminals),
            'stats': stats,
        })


# ============================================================
# 7. ALERTES
# ============================================================

class AlertsView(APIView):
    """GET /api/telemetry-stream/alerts/"""

    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)

        kits_with_alerts = api.get_kits_with_alerts()

        alert_counts = {}
        for kit in kits_with_alerts:
            for alert in kit['alerts']:
                code = alert['code']
                alert_counts[code] = alert_counts.get(code, 0) + 1

        return Response({
            'timestamp': datetime.now().isoformat(),
            'total_kits_with_alerts': len(kits_with_alerts),
            'alerts_distribution': [
                {'code': k, 'count': v, 'label': ALERT_MAPPING.get(k, f'Alerte {k}')}
                for k, v in sorted(alert_counts.items(), key=lambda x: x[1], reverse=True)
            ],
            'kits': kits_with_alerts,
        })


class AlertsStatsView(APIView):
    """GET /api/telemetry-stream/alerts/stats/"""

    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)

        kits_with_alerts = api.get_kits_with_alerts()

        alert_counts = {}
        for kit in kits_with_alerts:
            for alert in kit['alerts']:
                code = alert['code']
                alert_counts[code] = alert_counts.get(code, 0) + 1

        total_alerts   = sum(alert_counts.values())
        critical_codes = [55, 53, 63, 80]
        critical_alerts = sum(v for k, v in alert_counts.items() if k in critical_codes)

        return Response({
            'total_kits_with_alerts': len(kits_with_alerts),
            'total_alerts': total_alerts,
            'critical_alerts': critical_alerts,
            'most_common_alert': max(alert_counts.items(), key=lambda x: x[1])[0] if alert_counts else None,
            'alert_distribution': alert_counts,
        })


# ============================================================
# 8. RAPPORTS
# ============================================================

class FullReportView(APIView):
    """GET /api/telemetry-stream/reports/full/"""

    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)
        return Response(api.get_report())


class DailyReportView(APIView):
    """GET /api/telemetry-stream/reports/daily/"""

    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)
        return Response(api.get_daily_report())


class WeeklyReportView(APIView):
    """GET /api/telemetry-stream/reports/weekly/"""

    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)
        report = api.get_report()
        report['period'] = 'weekly'
        report['period_days'] = 7
        return Response(report)


class ExportDataView(APIView):
    """GET /api/telemetry-stream/reports/export/"""

    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)

        csv_data = api.export_csv()

        from django.http import HttpResponse
        response = HttpResponse(csv_data, content_type='text/csv')
        response['Content-Disposition'] = (
            f'attachment; filename="starlink_report_{datetime.now().date()}.csv"'
        )
        return response


# ============================================================
# 9. DASHBOARD
# ============================================================

class DashboardView(APIView):
    """GET /api/telemetry-stream/dashboard/"""

    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)

        report    = api.get_report()
        terminals = data.get('user_terminals', [])

        kits_issues = []
        for terminal in terminals:
            issues = []
            if (terminal.get('ObstructionPercentTime', 0) or 0) > 10:
                issues.append('obstruction')
            if (terminal.get('SignalQuality', 0) or 0) < 0.7:
                issues.append('signal')
            # ✅ Correction : ActiveAlert sans 's'
            if terminal.get('ActiveAlert', []):
                issues.append('alerts')
            if issues:
                kits_issues.append({'device_id': terminal.get('DeviceId'), 'issues': issues})

        return Response({
            'timestamp': datetime.now().isoformat(),
            'summary':          report['summary'],
            'clients':          report['clients'],
            'obstruction':      report['obstruction'],
            'signal':           report['signal'],
            'alerts':           report['alerts'],
            'kits_with_issues': kits_issues[:20],
        })


class DashboardSummaryView(APIView):
    """GET /api/telemetry-stream/dashboard/summary/"""

    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)

        report = api.get_report()
        return Response({
            'timestamp':     datetime.now().isoformat(),
            'total_kits':    report['summary']['total_kits'],
            'online':        report['summary']['online_kits'],
            'offline':       report['summary']['offline_kits'],
            'obstructed':    (report['obstruction']['moderate'] +
                              report['obstruction']['severe'] +
                              report['obstruction']['critical']),
            'misaligned':    report['signal']['warning'] + report['signal']['critical'],
            'with_alerts':   report['alerts']['kits_with_alerts'],
            'total_clients': report['clients']['total'],
            'avg_clients':   report['clients']['average_per_kit'],
        })


# ============================================================
# 10. RECOMMANDATIONS
# ============================================================

class RecommendationsView(APIView):
    """GET /api/telemetry-stream/recommendations/"""

    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)

        terminals = data.get('user_terminals', [])
        recommendations = []

        offline = [t for t in terminals if get_kit_status(t)['status'] == 'offline']
        if offline:
            recommendations.append({
                'priority': 'critical',
                'category': 'offline',
                'title':    f"{len(offline)} kits sont hors ligne",
                'action':   "Vérifier l'alimentation et la connexion réseau",
                'devices':  [t.get('DeviceId') for t in offline[:5]],
            })

        severe_obstruction = [t for t in terminals if (t.get('ObstructionPercentTime', 0) or 0) > 10]
        if severe_obstruction:
            recommendations.append({
                'priority': 'high',
                'category': 'obstruction',
                'title':    f"{len(severe_obstruction)} kits ont une obstruction sévère",
                'action':   "Couper les arbres ou déplacer le kit",
                'devices':  [t.get('DeviceId') for t in severe_obstruction[:5]],
            })

        misaligned = [t for t in terminals if (t.get('SignalQuality', 0) or 0) < 0.6]
        if misaligned:
            recommendations.append({
                'priority': 'high',
                'category': 'alignment',
                'title':    f"{len(misaligned)} kits ont un signal faible",
                'action':   "Réorienter l'antenne vers le satellite",
                'devices':  [t.get('DeviceId') for t in misaligned[:5]],
            })

        return Response({
            'timestamp': datetime.now().isoformat(),
            'recommendations': recommendations,
            'summary': {
                'critical': sum(1 for r in recommendations if r['priority'] == 'critical'),
                'high':     sum(1 for r in recommendations if r['priority'] == 'high'),
                'total':    len(recommendations),
            },
        })


# ============================================================
# 11. ALL DEVICES
# ============================================================

class AllDevicesView(APIView):
    """GET /api/telemetry-stream/devices/all/"""

    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)

        routers   = data.get('routers', [])
        terminals = data.get('user_terminals', [])

        terminal_ids = {t.get('DeviceId') for t in terminals}

        orphan_routers = []
        for router in routers:
            dish_id = router.get('DishId')
            if dish_id and dish_id not in terminal_ids:
                orphan_routers.append({
                    'router_id':     router.get('DeviceId'),
                    'dish_id':       dish_id,
                    'status':        'terminal_offline',
                    'router_uptime': router.get('WifiUptimeS', 0),
                    'clients':       router.get('Clients', 0) or 0,
                })

        return Response({
            'total_terminals': len(terminals),
            'total_routers':   len(routers),
            'orphan_routers':  orphan_routers,
            'terminals':       terminals,
        })
