# starlink/views.py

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

STARLINK_ENDPOINT = "https://apps.mediabox.bi:8030/starlink/telemetry/stream/"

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
# FONCTIONS UTILITAIRES AVEC PAGINATION
# ============================================================

def get_telemetry_data() -> Optional[Dict]:
    """
    Récupère TOUTES les données depuis l'endpoint Starlink
    Gère la pagination avec batchSize
    """
    try:
        # Utiliser batchSize = 1000 pour récupérer PLUS de données
        params = {
            "batchSize": 1000,      # ← 1000 au lieu de 50
            "maxLingerMs": 15000
        }
        
        response = requests.get(STARLINK_ENDPOINT, params=params, timeout=30)
        
        if response.status_code == 200:
            return response.json()
        else:
            logger.error(f"Erreur HTTP {response.status_code}")
            return None
    except Exception as e:
        logger.error(f"Erreur: {e}")
        return None


def get_telemetry_data_paginated() -> Optional[Dict]:
    """
    Récupère TOUTES les données avec pagination automatique
    """
    try:
        all_values = []
        column_names = None
        metadata = None
        cursor = None
        batch_size = 1000
        total = 0
        page = 0
        
        while True:
            params = {
                "batchSize": batch_size,
                "maxLingerMs": 15000
            }
            
            # Ajouter le curseur si disponible
            if cursor:
                params["cursor"] = cursor
            
            response = requests.get(STARLINK_ENDPOINT, params=params, timeout=30)
            
            if response.status_code != 200:
                logger.error(f"Erreur HTTP {response.status_code} sur la page {page}")
                break
            
            data = response.json()
            values = data.get('data', {}).get('values', [])
            
            if not values:
                break
            
            all_values.extend(values)
            total += len(values)
            
            # Garder les colonnes (première page)
            if column_names is None:
                column_names = data.get('data', {}).get('columnNamesByDeviceType', {})
            
            if metadata is None:
                metadata = data.get('metadata', {})
            
            # Récupérer le curseur pour la page suivante
            cursor = data.get('cursor')
            page += 1
            
            logger.info(f"Page {page}: {len(values)} enregistrements, total: {total}")
            
            # Si pas de curseur ou moins que batch_size, c'est la dernière page
            if not cursor or len(values) < batch_size:
                break
        
        logger.info(f"✅ Récupération terminée: {total} enregistrements au total")
        
        return {
            'data': {
                'values': all_values,
                'columnNamesByDeviceType': column_names or {}
            },
            'metadata': metadata or {},
            'pagination': {
                'total': total,
                'batch_size': batch_size,
                'pages': page
            }
        }
        
    except Exception as e:
        logger.error(f"Erreur lors de la récupération: {e}")
        return None


def parse_telemetry_data(data: Dict) -> Dict[str, List[Dict]]:
    """Parse les données brutes en dictionnaires organisés par type"""
    if not data or 'data' not in data:
        return {'user_terminals': [], 'routers': [], 'ip_allocs': []}
    
    values = data['data']['values']
    column_names = data['data']['columnNamesByDeviceType']
    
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
    """Récupère et parse les dernières données"""
    raw_data = get_telemetry_data()
    if not raw_data:
        return {}
    parsed_data = parse_telemetry_data(raw_data)
    parsed_data['metadata'] = raw_data.get('metadata', {})
    parsed_data['raw_timestamp'] = datetime.now().isoformat()
    return parsed_data


def get_latest_data_paginated() -> Dict:
    """Récupère et parse les dernières données avec pagination"""
    raw_data = get_telemetry_data_paginated()
    if not raw_data:
        return {}
    parsed_data = parse_telemetry_data(raw_data)
    parsed_data['metadata'] = raw_data.get('metadata', {})
    parsed_data['pagination'] = raw_data.get('pagination', {})
    parsed_data['raw_timestamp'] = datetime.now().isoformat()
    return parsed_data


def get_kit_status(terminal: Dict) -> Dict:
    """Détermine le statut d'un kit"""
    uptime = terminal.get('Uptime', 0)
    signal = terminal.get('SignalQuality', 0)
    
    if uptime <= 0 or signal <= 0:
        return {'online': False, 'status': 'offline', 'uptime_seconds': uptime}
    elif uptime < 300:
        return {'online': True, 'status': 'recently_rebooted', 'uptime_seconds': uptime}
    else:
        return {'online': True, 'status': 'online', 'uptime_seconds': uptime}


def get_all_kits_status(data: Dict) -> List[Dict]:
    """Récupère tous les kits avec leur statut"""
    terminals = data.get('user_terminals', [])
    routers = data.get('routers', [])
    
    routers_by_dish = {r.get('DishId'): r for r in routers if r.get('DishId')}
    
    kits = []
    for terminal in terminals:
        device_id = terminal.get('DeviceId')
        if not device_id:
            continue
        
        router = routers_by_dish.get(device_id, {})
        status = get_kit_status(terminal)
        
        kits.append({
            'device_id': device_id,
            'status': status,
            'signal_quality': terminal.get('SignalQuality', 0),
            'obstruction_percent': terminal.get('ObstructionPercentTime', 0),
            'clients_total': router.get('Clients', 0) if router else 0,
            'alerts': terminal.get('ActiveAlerts', []),
            'software_version': terminal.get('RunningSoftwareVersion', ''),
            'country': terminal.get('CountryCode', ''),
            'last_update': datetime.fromtimestamp(
                terminal.get('UtcTimestampNs', 0) / 1e9
            ).isoformat() if terminal.get('UtcTimestampNs') else None
        })
    
    return kits


def get_clients_statistics(data: Dict) -> Dict:
    """Statistiques globales des clients connectés"""
    routers = data.get('routers', [])
    
    clients_data = []
    for router in routers:
        dish_id = router.get('DishId')
        if dish_id:
            clients_data.append({
                'dish_id': dish_id,
                'total_clients': router.get('Clients', 0),
                'clients_2ghz': router.get('Clients2Ghz', 0),
                'clients_5ghz': router.get('Clients5Ghz', 0),
                'clients_eth': router.get('ClientsEth', 0)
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
        'distribution': distribution
    }


def get_obstructed_kits(data: Dict, threshold: float = 5) -> List[Dict]:
    """Liste des kits avec obstruction dépassant un seuil"""
    terminals = data.get('user_terminals', [])
    
    obstructed = []
    for terminal in terminals:
        obstruction = terminal.get('ObstructionPercentTime', 0)
        if obstruction > threshold:
            obstructed.append({
                'device_id': terminal.get('DeviceId'),
                'obstruction_percent': round(obstruction, 2),
                'signal_quality': terminal.get('SignalQuality', 0),
                'latency_ms': terminal.get('PingLatencyMsAvg', 0),
                'alerts': terminal.get('ActiveAlerts', [])
            })
    
    obstructed.sort(key=lambda x: x['obstruction_percent'], reverse=True)
    return obstructed


def get_misaligned_kits(data: Dict, threshold: float = 0.7) -> List[Dict]:
    """Liste des kits mal alignés"""
    terminals = data.get('user_terminals', [])
    
    misaligned = []
    for terminal in terminals:
        signal = terminal.get('SignalQuality', 0)
        if signal < threshold:
            misaligned.append({
                'device_id': terminal.get('DeviceId'),
                'signal_quality': round(signal, 2),
                'latency_ms': terminal.get('PingLatencyMsAvg', 0),
                'packet_loss': terminal.get('PingDropRateAvg', 0),
                'obstruction': terminal.get('ObstructionPercentTime', 0),
                'alerts': terminal.get('ActiveAlerts', [])
            })
    
    misaligned.sort(key=lambda x: x['signal_quality'])
    return misaligned


def get_kits_with_alerts(data: Dict) -> List[Dict]:
    """Liste des kits avec alertes actives"""
    terminals = data.get('user_terminals', [])
    
    kits_with_alerts = []
    for terminal in terminals:
        alerts = terminal.get('ActiveAlerts', [])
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
    """Génère un rapport complet de tous les kits"""
    terminals = data.get('user_terminals', [])
    routers = data.get('routers', [])
    
    total_kits = len(terminals)
    online_kits = sum(1 for t in terminals if get_kit_status(t)['online'])
    
    # Statistiques d'obstruction
    obstruction_stats = {'clear': 0, 'moderate': 0, 'severe': 0, 'critical': 0}
    for t in terminals:
        obs = t.get('ObstructionPercentTime', 0)
        if obs <= 5:
            obstruction_stats['clear'] += 1
        elif obs <= 10:
            obstruction_stats['moderate'] += 1
        elif obs <= 20:
            obstruction_stats['severe'] += 1
        else:
            obstruction_stats['critical'] += 1
    
    # Statistiques de signal
    signal_stats = {'good': 0, 'warning': 0, 'critical': 0}
    for t in terminals:
        sig = t.get('SignalQuality', 0)
        if sig >= 0.8:
            signal_stats['good'] += 1
        elif sig >= 0.5:
            signal_stats['warning'] += 1
        else:
            signal_stats['critical'] += 1
    
    # Statistiques clients
    total_clients = sum(r.get('Clients', 0) for r in routers)
    avg_clients = total_clients / len(routers) if routers else 0
    
    # Alertes
    kits_with_alerts = sum(1 for t in terminals if t.get('ActiveAlerts', []))
    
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
            'average_per_kit': round(avg_clients, 1)
        },
        'alerts': {
            'kits_with_alerts': kits_with_alerts
        }
    }


def generate_daily_report(data: Dict) -> Dict:
    """Génère un rapport journalier simplifié"""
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
            'kits_with_obstruction': full_report['obstruction']['moderate'] + 
                                      full_report['obstruction']['severe'] + 
                                      full_report['obstruction']['critical'],
            'kits_offline': full_report['summary']['offline_kits']
        }
    }


def export_to_csv(data: Dict) -> str:
    """Exporte les données au format CSV"""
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
        status = get_kit_status(terminal)
        
        writer.writerow([
            device_id,
            status['status'],
            terminal.get('Uptime', 0),
            terminal.get('SignalQuality', 0),
            round(terminal.get('DownlinkThroughput', 0), 2),
            round(terminal.get('UplinkThroughput', 0), 2),
            terminal.get('PingLatencyMsAvg', 0),
            round(terminal.get('PingDropRateAvg', 0) * 100, 2),
            round(terminal.get('ObstructionPercentTime', 0), 2),
            router.get('Clients', 0),
            terminal.get('RunningSoftwareVersion', ''),
            terminal.get('CountryCode', ''),
            ','.join(str(a) for a in terminal.get('ActiveAlerts', [])),
            datetime.fromtimestamp(terminal.get('UtcTimestampNs', 0) / 1e9).isoformat()
            if terminal.get('UtcTimestampNs') else ''
        ])
    
    return output.getvalue()


# ============================================================
# CLASSE PRINCIPALE STARLINK API
# ============================================================

class StarlinkAPI:
    """
    Classe principale pour interagir avec l'API Starlink
    """
    
    def __init__(self, endpoint: str = STARLINK_ENDPOINT):
        self.endpoint = endpoint
        self._data = None
    
    def fetch(self, use_pagination: bool = True) -> Dict:
        """Récupère les dernières données"""
        if use_pagination:
            self._data = get_latest_data_paginated()
        else:
            self._data = get_latest_data()
        return self._data
    
    def get_kits(self) -> List[Dict]:
        """Récupère tous les kits avec leur statut"""
        if not self._data:
            self.fetch()
        return get_all_kits_status(self._data)
    
    def get_online_kits(self) -> List[Dict]:
        """Récupère les kits en ligne"""
        kits = self.get_kits()
        return [k for k in kits if k['status']['online']]
    
    def get_offline_kits(self) -> List[Dict]:
        """Récupère les kits hors ligne"""
        kits = self.get_kits()
        return [k for k in kits if not k['status']['online']]
    
    def get_clients(self) -> Dict:
        """Récupère les statistiques des clients"""
        if not self._data:
            self.fetch()
        return get_clients_statistics(self._data)
    
    def get_obstructed_kits(self, threshold: float = 5) -> List[Dict]:
        """Récupère les kits obstrués"""
        if not self._data:
            self.fetch()
        return get_obstructed_kits(self._data, threshold)
    
    def get_misaligned_kits(self, threshold: float = 0.7) -> List[Dict]:
        """Récupère les kits mal alignés"""
        if not self._data:
            self.fetch()
        return get_misaligned_kits(self._data, threshold)
    
    def get_kits_with_alerts(self) -> List[Dict]:
        """Récupère les kits avec alertes"""
        if not self._data:
            self.fetch()
        return get_kits_with_alerts(self._data)
    
    def get_report(self) -> Dict:
        """Génère un rapport complet"""
        if not self._data:
            self.fetch()
        return generate_full_report(self._data)
    
    def get_daily_report(self) -> Dict:
        """Génère un rapport journalier"""
        if not self._data:
            self.fetch()
        return generate_daily_report(self._data)
    
    def export_csv(self) -> str:
        """Exporte en CSV"""
        if not self._data:
            self.fetch()
        return export_to_csv(self._data)
    
    def refresh(self):
        """Rafraîchit les données"""
        self._data = None
        self.fetch()


# ============================================================
# 1. ENDPOINT EXISTANT (Données brutes)
# ============================================================

class TelemetryStreamView(APIView):
    """GET /telemetry/stream/ - Données brutes"""
    
    def get(self, request):
        # Récupérer avec batch_size = 1000
        data = get_telemetry_data()
        if data:
            return Response(data)
        return Response({"error": "Erreur de récupération"}, status=500)


# ============================================================
# 1.1 NOUVEL ENDPOINT AVEC PAGINATION
# ============================================================

class TelemetryStreamPaginatedView(APIView):
    """GET /telemetry/stream-paginated/ - Données brutes avec pagination"""
    
    def get(self, request):
        data = get_telemetry_data_paginated()
        if data:
            return Response(data)
        return Response({"error": "Erreur de récupération"}, status=500)


# ============================================================
# 2. KITS - Gestion des kits
# ============================================================

class KitsListView(APIView):
    """GET /api/telemetry-stream/kits/ - Liste de tous les kits avec filtres"""
    
    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch(use_pagination=True)  # ← Utiliser la pagination
        
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)
        
        # Récupérer tous les kits
        kits = api.get_kits()
        
        # ============================================================
        # FILTRES
        # ============================================================
        
        # 1. Filtre par device_id exact
        device_id = request.query_params.get('device_id')
        if device_id:
            kits = [k for k in kits if k['device_id'] == device_id]
        
        # 2. Filtre par recherche (device_id partiel)
        search = request.query_params.get('search')
        if search:
            kits = [k for k in kits if search.lower() in k['device_id'].lower()]
        
        # 3. Filtre par statut (online/offline)
        status = request.query_params.get('status')
        if status:
            if status.lower() == 'online':
                kits = [k for k in kits if k['status']['online']]
            elif status.lower() == 'offline':
                kits = [k for k in kits if not k['status']['online']]
        
        # 4. Filtre par obstruction (supérieur à)
        obstruction_gt = request.query_params.get('obstruction__gt')
        if obstruction_gt:
            kits = [k for k in kits if k['obstruction_percent'] > float(obstruction_gt)]
        
        # 5. Filtre par obstruction (inférieur à)
        obstruction_lt = request.query_params.get('obstruction__lt')
        if obstruction_lt:
            kits = [k for k in kits if k['obstruction_percent'] < float(obstruction_lt)]
        
        # 6. Filtre par signal (supérieur à)
        signal_gt = request.query_params.get('signal__gt')
        if signal_gt:
            kits = [k for k in kits if k['signal_quality'] > float(signal_gt)]
        
        # 7. Filtre par signal (inférieur à)
        signal_lt = request.query_params.get('signal__lt')
        if signal_lt:
            kits = [k for k in kits if k['signal_quality'] < float(signal_lt)]
        
        # 8. Filtre par clients (supérieur à)
        clients_gt = request.query_params.get('clients__gt')
        if clients_gt:
            kits = [k for k in kits if k['clients_total'] > int(clients_gt)]
        
        # 9. Filtre par clients (inférieur à)
        clients_lt = request.query_params.get('clients__lt')
        if clients_lt:
            kits = [k for k in kits if k['clients_total'] < int(clients_lt)]
        
        # 10. Filtre par pays
        country = request.query_params.get('country')
        if country:
            kits = [k for k in kits if country.upper() in k['country'].upper()]
        
        # 11. Filtre par version logicielle
        software = request.query_params.get('software')
        if software:
            kits = [k for k in kits if software.lower() in k['software_version'].lower()]
        
        # 12. Filtre par alertes (kits avec alertes)
        has_alerts = request.query_params.get('has_alerts')
        if has_alerts:
            if has_alerts.lower() == 'true':
                kits = [k for k in kits if k['alerts']]
            elif has_alerts.lower() == 'false':
                kits = [k for k in kits if not k['alerts']]
        
        # 13. Filtre par alerte spécifique
        alert_code = request.query_params.get('alert_code')
        if alert_code:
            kits = [k for k in kits if int(alert_code) in k['alerts']]
        
        # 14. Filtre par uptime (supérieur à x secondes)
        uptime_gt = request.query_params.get('uptime__gt')
        if uptime_gt:
            kits = [k for k in kits if k['status'].get('uptime_seconds', 0) > int(uptime_gt)]
        
        # 15. Limite (nombre max de résultats)
        limit = request.query_params.get('limit')
        if limit:
            kits = kits[:int(limit)]
        
        # 16. Tri
        sort_by = request.query_params.get('sort_by', 'device_id')
        sort_order = request.query_params.get('sort_order', 'asc')
        
        reverse = sort_order.lower() == 'desc'
        if sort_by in ['device_id', 'signal_quality', 'obstruction_percent', 'clients_total']:
            kits.sort(key=lambda k: k.get(sort_by, 0), reverse=reverse)
        elif sort_by == 'uptime':
            kits.sort(key=lambda k: k['status'].get('uptime_seconds', 0), reverse=reverse)
        elif sort_by == 'status':
            kits.sort(key=lambda k: k['status'].get('online', False), reverse=reverse)
        
        # ============================================================
        # STATISTIQUES APRÈS FILTRAGE
        # ============================================================
        online = sum(1 for k in kits if k['status']['online'])
        
        return Response({
            'timestamp': datetime.now().isoformat(),
            'pagination': data.get('pagination', {}),
            'filters': {
                'applied': bool(device_id or search or status or obstruction_gt or obstruction_lt or 
                               signal_gt or signal_lt or clients_gt or clients_lt or
                               country or software or has_alerts or alert_code or uptime_gt),
                'device_id': device_id,
                'search': search,
                'status': status,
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
                'sort_order': sort_order
            },
            'total_kits': len(kits),
            'online_kits': online,
            'offline_kits': len(kits) - online,
            'online_percentage': round((online / len(kits) * 100) if kits else 0, 1),
            'kits': kits
        })

# ... (le reste des classes reste identique)
class KitsStatsView(APIView):
    """GET /api/telemetry-stream/kits/stats/ - Statistiques globales"""
    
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
            'alerts': report['alerts']
        })


class OnlineKitsView(APIView):
    """GET /api/telemetry-stream/kits/online/ - Kits en ligne"""
    
    def get(self, request):
        api = StarlinkAPI()
        online = api.get_online_kits()
        
        return Response({
            'count': len(online),
            'online_kits': [k['device_id'] for k in online]
        })


class OfflineKitsView(APIView):
    """GET /api/telemetry-stream/kits/offline/ - Kits hors ligne"""
    
    def get(self, request):
        api = StarlinkAPI()
        offline = api.get_offline_kits()
        
        return Response({
            'count': len(offline),
            'offline_kits': [k['device_id'] for k in offline]
        })


class KitsWithAlertsView(APIView):
    """GET /api/telemetry-stream/kits/alerts/ - Kits avec alertes"""
    
    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)
        
        kits_with_alerts = api.get_kits_with_alerts()
        
        return Response({
            'count': len(kits_with_alerts),
            'kits': kits_with_alerts
        })


class ObstructedKitsView(APIView):
    """GET /api/telemetry-stream/kits/obstructed/ - Kits avec obstruction"""
    
    def get(self, request):
        threshold = float(request.query_params.get('threshold', 5))
        
        api = StarlinkAPI()
        data = api.fetch()
        
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)
        
        obstructed = api.get_obstructed_kits(threshold)
        
        return Response({
            'threshold': threshold,
            'count': len(obstructed),
            'kits': obstructed
        })


class MisalignedKitsView(APIView):
    """GET /api/telemetry-stream/kits/misaligned/ - Kits mal alignés"""
    
    def get(self, request):
        threshold = float(request.query_params.get('threshold', 0.7))
        
        api = StarlinkAPI()
        data = api.fetch()
        
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)
        
        misaligned = api.get_misaligned_kits(threshold)
        
        return Response({
            'threshold': threshold,
            'count': len(misaligned),
            'kits': misaligned
        })


class KitDetailView(APIView):
    """GET /api/telemetry-stream/kits/<device_id>/ - Détails d'un kit"""
    
    def get(self, request, device_id):
        api = StarlinkAPI()
        data = api.fetch()
        
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)
        
        terminals = data.get('user_terminals', [])
        routers = data.get('routers', [])
        ip_allocs = data.get('ip_allocs', [])
        
        # Trouver le terminal
        terminal = next((t for t in terminals if t.get('DeviceId') == device_id), None)
        if not terminal:
            return Response({"error": f"Kit {device_id} non trouvé"}, status=404)
        
        # Routeur associé
        router = next((r for r in routers if r.get('DishId') == device_id), {})
        
        # IP allocations
        ip_alloc = next((i for i in ip_allocs 
                        if i.get('DeviceId', '').replace('ip-', '') == device_id), {})
        
        # Décoder les alertes
        alerts = []
        for a in terminal.get('ActiveAlerts', []):
            alerts.append({
                'code': a,
                'label': ALERT_MAPPING.get(a, f'Alerte {a}'),
                'french': ALERT_FRENCH.get(a, f'Alerte {a}')
            })
        
        return Response({
            'device_id': device_id,
            'status': get_kit_status(terminal),
            'signal_quality': terminal.get('SignalQuality', 0),
            'performance': {
                'downlink_mbps': round(terminal.get('DownlinkThroughput', 0), 2),
                'uplink_mbps': round(terminal.get('UplinkThroughput', 0), 2),
                'latency_ms': terminal.get('PingLatencyMsAvg', 0),
                'packet_loss': terminal.get('PingDropRateAvg', 0)
            },
            'environment': {
                'obstruction_percent': round(terminal.get('ObstructionPercentTime', 0), 2),
                'country': terminal.get('CountryCode', ''),
                'h3_cell': terminal.get('H3CellId'),
                'in_territorial_waters': terminal.get('InTerritorialWaters', False)
            },
            'clients': {
                'total': router.get('Clients', 0),
                '2ghz': router.get('Clients2Ghz', 0),
                '5ghz': router.get('Clients5Ghz', 0),
                'ethernet': router.get('ClientsEth', 0)
            } if router else {},
            'network': {
                'ipv4': ip_alloc.get('Ipv4', []),
                'ipv6': ip_alloc.get('Ipv6Ue', [])
            } if ip_alloc else {},
            'software': {
                'version': terminal.get('RunningSoftwareVersion', ''),
                'update_seconds_remaining': terminal.get('SecondsUntilSwupdateRebootPossible', -1)
            },
            'alerts': alerts,
            'last_update': datetime.fromtimestamp(
                terminal.get('UtcTimestampNs', 0) / 1e9
            ).isoformat() if terminal.get('UtcTimestampNs') else None
        })


# ============================================================
# 3. CLIENTS - Gestion des clients connectés
# ============================================================

class ClientsStatsView(APIView):
    """GET /api/telemetry-stream/clients/ - Statistiques des clients"""
    
    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)
        
        clients = api.get_clients()
        
        return Response({
            'timestamp': datetime.now().isoformat(),
            'clients': clients
        })


class ClientsPerKitView(APIView):
    """GET /api/telemetry-stream/clients/per-kit/ - Clients par kit"""
    
    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)
        
        routers = data.get('routers', [])
        
        kits_clients = []
        for router in routers:
            dish_id = router.get('DishId')
            if dish_id:
                kits_clients.append({
                    'device_id': dish_id,
                    'clients': router.get('Clients', 0),
                    'wifi_2ghz': router.get('Clients2Ghz', 0),
                    'wifi_5ghz': router.get('Clients5Ghz', 0),
                    'ethernet': router.get('ClientsEth', 0)
                })
        
        kits_clients.sort(key=lambda x: x['clients'], reverse=True)
        
        return Response({
            'count': len(kits_clients),
            'kits': kits_clients
        })


class ClientsSummaryView(APIView):
    """GET /api/telemetry-stream/clients/summary/ - Résumé des clients"""
    
    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)
        
        routers = data.get('routers', [])
        
        total = sum(r.get('Clients', 0) for r in routers)
        total_2ghz = sum(r.get('Clients2Ghz', 0) for r in routers)
        total_5ghz = sum(r.get('Clients5Ghz', 0) for r in routers)
        total_eth = sum(r.get('ClientsEth', 0) for r in routers)
        
        return Response({
            'total_clients': total,
            'breakdown': {
                'wifi_2ghz': total_2ghz,
                'wifi_5ghz': total_5ghz,
                'ethernet': total_eth
            },
            'kits_count': len(routers)
        })


# ============================================================
# 4. PERFORMANCE - Métriques de performance
# ============================================================

class PerformanceView(APIView):
    """GET /api/telemetry-stream/performance/ - Performance globale"""
    
    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)
        
        terminals = data.get('user_terminals', [])
        
        if not terminals:
            return Response({"message": "Aucune donnée de performance"})
        
        downlinks = [t.get('DownlinkThroughput', 0) for t in terminals]
        uplinks = [t.get('UplinkThroughput', 0) for t in terminals]
        latencies = [t.get('PingLatencyMsAvg', 0) for t in terminals]
        signals = [t.get('SignalQuality', 0) for t in terminals]
        
        good = sum(1 for t in terminals 
                  if t.get('DownlinkThroughput', 0) > 5 and t.get('PingLatencyMsAvg', 0) < 50)
        
        return Response({
            'timestamp': datetime.now().isoformat(),
            'averages': {
                'downlink_mbps': round(sum(downlinks) / len(downlinks), 2),
                'uplink_mbps': round(sum(uplinks) / len(uplinks), 2),
                'latency_ms': round(sum(latencies) / len(latencies), 1),
                'signal_quality': round(sum(signals) / len(signals), 2)
            },
            'extremes': {
                'max_downlink_mbps': round(max(downlinks), 2),
                'min_downlink_mbps': round(min(downlinks), 2),
                'max_latency_ms': round(max(latencies), 1),
                'min_latency_ms': round(min(latencies), 1)
            },
            'performance_rating': {
                'good': good,
                'poor': len(terminals) - good,
                'total': len(terminals)
            }
        })


class PerformanceRankingView(APIView):
    """GET /api/telemetry-stream/performance/ranking/ - Classement des kits"""
    
    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)
        
        terminals = data.get('user_terminals', [])
        
        ranked = []
        for terminal in terminals:
            downlink = terminal.get('DownlinkThroughput', 0)
            latency = terminal.get('PingLatencyMsAvg', 0)
            signal = terminal.get('SignalQuality', 0)
            
            # Score de performance (0-1)
            score = (downlink / 10 * 0.5) + (signal * 0.3) + (max(0, 1 - latency / 100) * 0.2)
            score = min(score, 1.0)
            
            ranked.append({
                'device_id': terminal.get('DeviceId'),
                'score': round(score, 3),
                'downlink_mbps': round(downlink, 2),
                'latency_ms': round(latency, 1),
                'signal_quality': round(signal, 2),
                'obstruction': round(terminal.get('ObstructionPercentTime', 0), 2)
            })
        
        ranked.sort(key=lambda x: x['score'], reverse=True)
        
        return Response({
            'timestamp': datetime.now().isoformat(),
            'total_kits': len(ranked),
            'top_10': ranked[:10],
            'bottom_10': ranked[-10:] if len(ranked) >= 10 else ranked
        })


# ============================================================
# 5. OBSTRUCTION - Gestion de l'obstruction
# ============================================================

class ObstructionStatsView(APIView):
    """GET /api/telemetry-stream/obstruction/stats/ - Statistiques d'obstruction"""
    
    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)
        
        terminals = data.get('user_terminals', [])
        
        stats = {'clear': 0, 'moderate': 0, 'severe': 0, 'critical': 0}
        total_obs = 0
        
        for terminal in terminals:
            obs = terminal.get('ObstructionPercentTime', 0)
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
            'kits_with_obstruction': stats['moderate'] + stats['severe'] + stats['critical']
        })


# ============================================================
# 6. ALIGNEMENT - Gestion de l'alignement
# ============================================================

class AlignmentStatsView(APIView):
    """GET /api/telemetry-stream/alignment/stats/ - Statistiques d'alignement"""
    
    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)
        
        terminals = data.get('user_terminals', [])
        
        stats = {'good': 0, 'warning': 0, 'critical': 0}
        
        for terminal in terminals:
            signal = terminal.get('SignalQuality', 0)
            if signal >= 0.8:
                stats['good'] += 1
            elif signal >= 0.5:
                stats['warning'] += 1
            else:
                stats['critical'] += 1
        
        return Response({
            'timestamp': datetime.now().isoformat(),
            'total_kits': len(terminals),
            'stats': stats
        })


# ============================================================
# 7. ALERTES - Gestion des alertes
# ============================================================

class AlertsView(APIView):
    """GET /api/telemetry-stream/alerts/ - Toutes les alertes"""
    
    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)
        
        kits_with_alerts = api.get_kits_with_alerts()
        
        # Compter les alertes par type
        alert_counts = {}
        for kit in kits_with_alerts:
            for alert in kit['alerts']:
                code = alert['code']
                alert_counts[code] = alert_counts.get(code, 0) + 1
        
        return Response({
            'timestamp': datetime.now().isoformat(),
            'total_kits_with_alerts': len(kits_with_alerts),
            'alerts_distribution': [{'code': k, 'count': v, 'label': ALERT_MAPPING.get(k, f'Alerte {k}')}
                                   for k, v in sorted(alert_counts.items(), key=lambda x: x[1], reverse=True)],
            'kits': kits_with_alerts
        })


class AlertsStatsView(APIView):
    """GET /api/telemetry-stream/alerts/stats/ - Statistiques des alertes"""
    
    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)
        
        kits_with_alerts = api.get_kits_with_alerts()
        
        # Compter les alertes par type
        alert_counts = {}
        for kit in kits_with_alerts:
            for alert in kit['alerts']:
                code = alert['code']
                alert_counts[code] = alert_counts.get(code, 0) + 1
        
        total_alerts = sum(alert_counts.values())
        critical_codes = [55, 53, 63, 80]
        critical_alerts = sum(v for k, v in alert_counts.items() if k in critical_codes)
        
        return Response({
            'total_kits_with_alerts': len(kits_with_alerts),
            'total_alerts': total_alerts,
            'critical_alerts': critical_alerts,
            'most_common_alert': max(alert_counts.items(), key=lambda x: x[1])[0] if alert_counts else None,
            'alert_distribution': alert_counts
        })


# ============================================================
# 8. RAPPORTS - Génération de rapports
# ============================================================

class FullReportView(APIView):
    """GET /api/telemetry-stream/reports/full/ - Rapport complet"""
    
    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)
        
        report = api.get_report()
        
        return Response(report)


class DailyReportView(APIView):
    """GET /api/telemetry-stream/reports/daily/ - Rapport journalier"""
    
    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)
        
        report = api.get_daily_report()
        
        return Response(report)


class WeeklyReportView(APIView):
    """GET /api/telemetry-stream/reports/weekly/ - Rapport hebdomadaire"""
    
    def get(self, request):
        # Note: Pour un vrai rapport hebdomadaire, il faudrait stocker les données
        # et faire une moyenne sur 7 jours. Ici on utilise les données actuelles.
        api = StarlinkAPI()
        data = api.fetch()
        
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)
        
        report = api.get_report()
        report['period'] = 'weekly'
        report['period_days'] = 7
        
        return Response(report)


class ExportDataView(APIView):
    """GET /api/telemetry-stream/reports/export/ - Export CSV"""
    
    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)
        
        csv_data = api.export_csv()
        
        # Retourner le CSV comme réponse
        from django.http import HttpResponse
        response = HttpResponse(csv_data, content_type='text/csv')
        response['Content-Disposition'] = f'attachment; filename="starlink_report_{datetime.now().date()}.csv"'
        
        return response


# ============================================================
# 9. DASHBOARD - Tableau de bord
# ============================================================

class DashboardView(APIView):
    """GET /api/telemetry-stream/dashboard/ - Dashboard complet"""
    
    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)
        
        report = api.get_report()
        
        # Kits avec problèmes
        terminals = data.get('user_terminals', [])
        kits_issues = []
        for terminal in terminals:
            issues = []
            if terminal.get('ObstructionPercentTime', 0) > 10:
                issues.append('obstruction')
            if terminal.get('SignalQuality', 0) < 0.7:
                issues.append('signal')
            if terminal.get('ActiveAlerts', []):
                issues.append('alerts')
            
            if issues:
                kits_issues.append({
                    'device_id': terminal.get('DeviceId'),
                    'issues': issues
                })
        
        return Response({
            'timestamp': datetime.now().isoformat(),
            'summary': report['summary'],
            'clients': report['clients'],
            'obstruction': report['obstruction'],
            'signal': report['signal'],
            'alerts': report['alerts'],
            'kits_with_issues': kits_issues[:20]  # Limiter à 20 pour le dashboard
        })


class DashboardSummaryView(APIView):
    """GET /api/telemetry-stream/dashboard/summary/ - Dashboard simplifié"""
    
    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)
        
        report = api.get_report()
        
        return Response({
            'timestamp': datetime.now().isoformat(),
            'total_kits': report['summary']['total_kits'],
            'online': report['summary']['online_kits'],
            'offline': report['summary']['offline_kits'],
            'obstructed': report['obstruction']['moderate'] + report['obstruction']['severe'] + report['obstruction']['critical'],
            'misaligned': report['signal']['warning'] + report['signal']['critical'],
            'with_alerts': report['alerts']['kits_with_alerts'],
            'total_clients': report['clients']['total'],
            'avg_clients': report['clients']['average_per_kit']
        })


# ============================================================
# 10. RECOMMANDATIONS - Suggestions d'actions
# ============================================================

class RecommendationsView(APIView):
    """GET /api/telemetry-stream/recommendations/ - Recommandations"""
    
    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)
        
        terminals = data.get('user_terminals', [])
        
        recommendations = []
        
        # Kits hors ligne
        offline = [t for t in terminals if get_kit_status(t)['status'] == 'offline']
        if offline:
            recommendations.append({
                'priority': 'critical',
                'category': 'offline',
                'title': f"{len(offline)} kits sont hors ligne",
                'action': 'Vérifier l\'alimentation et la connexion réseau',
                'devices': [t.get('DeviceId') for t in offline[:5]]
            })
        
        # Kits avec obstruction sévère
        severe_obstruction = [t for t in terminals if t.get('ObstructionPercentTime', 0) > 10]
        if severe_obstruction:
            recommendations.append({
                'priority': 'high',
                'category': 'obstruction',
                'title': f"{len(severe_obstruction)} kits ont une obstruction sévère",
                'action': 'Couper les arbres ou déplacer le kit',
                'devices': [t.get('DeviceId') for t in severe_obstruction[:5]]
            })
        
        # Kits mal alignés
        misaligned = [t for t in terminals if t.get('SignalQuality', 0) < 0.6]
        if misaligned:
            recommendations.append({
                'priority': 'high',
                'category': 'alignment',
                'title': f"{len(misaligned)} kits ont un signal faible",
                'action': 'Réorienter l\'antenne vers le satellite',
                'devices': [t.get('DeviceId') for t in misaligned[:5]]
            })
        
        return Response({
            'timestamp': datetime.now().isoformat(),
            'recommendations': recommendations,
            'summary': {
                'critical': sum(1 for r in recommendations if r['priority'] == 'critical'),
                'high': sum(1 for r in recommendations if r['priority'] == 'high'),
                'total': len(recommendations)
            }
        })
        

class AllDevicesView(APIView):
    """GET /api/telemetry-stream/devices/all/ - Tous les terminaux ET routeurs"""
    
    def get(self, request):
        api = StarlinkAPI()
        data = api.fetch()
        
        if not data:
            return Response({"error": "Données non disponibles"}, status=500)
        
        # Récupérer les routeurs et terminaux
        routers = data.get('routers', [])
        terminals = data.get('user_terminals', [])
        
        # Créer une liste des terminaux connus
        terminal_ids = [t.get('DeviceId') for t in terminals]
        
        # Identifier les routeurs dont le terminal est manquant
        orphan_routers = []
        for router in routers:
            dish_id = router.get('DishId')
            if dish_id and dish_id not in terminal_ids:
                orphan_routers.append({
                    'router_id': router.get('DeviceId'),
                    'dish_id': dish_id,
                    'status': 'terminal_offline',
                    'router_uptime': router.get('WifiUptimeS', 0),
                    'clients': router.get('Clients', 0)
                })
        
        return Response({
            'total_terminals': len(terminals),
            'total_routers': len(routers),
            'orphan_routers': orphan_routers,
            'terminals': terminals
        })        