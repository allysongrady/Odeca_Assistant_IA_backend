"""
Fournisseurs de données pour l'analyseur automatique
Intégration avec l'API Mediabox
"""
import logging
import requests
from typing import List, Dict, Any
from django.utils import timezone

logger = logging.getLogger(__name__)

# URL de l'API Mediabox
MEDIABOX_API_URL = "https://apps.mediabox.bi:8030/meteo/meteo_weather_observation/?format=json"


def fetch_mediabox_data() -> List[Dict[str, Any]]:
    """
    Récupère les données météo depuis l'API Mediabox
    
    Returns:
        Liste des données de zone au format pour l'analyse
    """
    try:
        response = requests.get(MEDIABOX_API_URL, verify=False, timeout=30)
        response.raise_for_status()
        data = response.json()
        
        return transform_mediabox_response(data)
        
    except requests.exceptions.RequestException as e:
        logger.error(f"Erreur récupération données Mediabox: {e}")
        return []
    except Exception as e:
        logger.error(f"Erreur traitement données Mediabox: {e}")
        return []


def transform_mediabox_response(api_response: Dict[str, Any]) -> List[Dict[str, Any]]:
    """
    Transforme la réponse de l'API Mediabox en format pour l'analyse
    
    Args:
        api_response: Réponse JSON de l'API Mediabox
    
    Returns:
        Liste des données de zone
    """
    results = api_response.get('results', [])
    
    if not results:
        return []
    
    # Grouper par station
    stations_data = {}
    for obs in results:
        station_info = obs.get('station_id', {})
        
        if isinstance(station_info, dict):
            station_id = station_info.get('station_id', 'UNKNOWN')
            zone_id = station_info.get('zone_id')
        else:
            station_id = str(station_info)
            zone_id = None
        
        if station_id not in stations_data:
            stations_data[station_id] = {
                'observations': [],
                'station_info': station_info if isinstance(station_info, dict) else {}
            }
        
        stations_data[station_id]['observations'].append(obs)
    
    # Transformer chaque station
    zones_data = []
    for station_id, data in stations_data.items():
        observations = data['observations']
        station_info = data['station_info']
        
        # Utiliser l'observation la plus récente
        latest = observations[0] if observations else {}
        
        # Extraire les données
        zone_id = station_info.get('zone_id')
        zone_identifier = f"ZONE_{zone_id}" if zone_id else f"STATION_{station_id}"
        
        # Conversion pouces -> mm
        precip_total_inches = latest.get('precip_total', 0) or 0
        pluie_mm_24h = precip_total_inches * 25.4
        
        # Estimation du niveau de rivière
        # Modèle simple: niveau de base + contribution de la pluie
        base_level = 1.5
        rain_contribution = (pluie_mm_24h / 20.0) * 0.3
        niveau_riviere_m = base_level + rain_contribution
        
        # Caractéristiques de la zone (par défaut ou depuis la config)
        zone_data = {
            'zone_id': zone_identifier,
            'pluie_mm_24h': pluie_mm_24h,
            'niveau_riviere_m': niveau_riviere_m,
            'pente_moyenne': 5.0,
            'population': 30000,
            'infrastructures_critiques': 10,
            'incidents_historiques': 3,
            
            # Métadonnées
            'station_id': station_id,
            'station_name': station_info.get('nom', ''),
            'province_id': station_info.get('province_id'),
            'commune_id': station_info.get('commune_id'),
            'admin_zone_id': zone_id,
            'latitude': station_info.get('latitude'),
            'longitude': station_info.get('longitude'),
            'obs_time': latest.get('obs_time_local'),
        }
        
        zones_data.append(zone_data)
    
    return zones_data


def get_zone_characteristics(zone_id: str) -> Dict[str, Any]:
    """
    Récupère les caractéristiques d'une zone
    
    Args:
        zone_id: Identifiant de la zone
    
    Returns:
        Caractéristiques de la zone
    """
    # Caractéristiques par défaut
    default = {
        'pente_moyenne': 5.0,
        'population': 30000,
        'infrastructures_critiques': 10,
        'incidents_historiques': 3,
        'base_river_level': 1.5,
    }
    
    # TODO: Charger depuis la base de données ZoneCharacteristics
    try:
        from .model import ZoneCharacteristics
        zone = ZoneCharacteristics.objects.filter(zone_id=zone_id).first()
        if zone:
            return {
                'pente_moyenne': zone.pente_moyenne,
                'population': zone.population,
                'infrastructures_critiques': zone.infrastructures_critiques,
                'incidents_historiques': zone.incidents_historiques,
                'base_river_level': zone.base_river_level,
            }
    except Exception:
        pass
    
    return default


def save_weather_observations(api_response: Dict[str, Any]) -> int:
    """
    Sauvegarde les observations météo en base de données
    
    Args:
        api_response: Réponse JSON de l'API Mediabox
    
    Returns:
        Nombre d'observations sauvegardées
    """
    from .model import WeatherStation, WeatherObservation
    
    results = api_response.get('results', [])
    saved_count = 0
    
    for obs in results:
        station_info = obs.get('station_id', {})
        
        if not isinstance(station_info, dict):
            continue
        
        station_id = station_info.get('station_id')
        if not station_id:
            continue
        
        # Créer ou mettre à jour la station
        station, _ = WeatherStation.objects.get_or_create(
            station_id=station_id,
            defaults={
                'name': station_info.get('nom', ''),
                'description': station_info.get('description', ''),
                'latitude': station_info.get('latitude'),
                'longitude': station_info.get('longitude'),
                'province_id': station_info.get('province_id'),
                'commune_id': station_info.get('commune_id'),
                'zone_id': station_info.get('zone_id'),
                'colline_id': station_info.get('colline_id'),
                'contact_name': f"{station_info.get('personne_prenom', '')} {station_info.get('persone_nom', '')}".strip(),
                'contact_email': station_info.get('personne_email', ''),
                'contact_tel': station_info.get('personne_tel', ''),
            }
        )
        
        # Vérifier si l'observation existe déjà
        epoch = obs.get('epoch')
        if WeatherObservation.objects.filter(station=station, epoch=epoch).exists():
            continue
        
        # Créer l'observation
        WeatherObservation.objects.create(
            station=station,
            obs_time_utc=obs.get('obs_time_utc'),
            obs_time_local=obs.get('obs_time_local'),
            epoch=epoch,
            temp_avg=obs.get('temp_avg'),
            temp_high=obs.get('temp_high'),
            temp_low=obs.get('temp_low'),
            humidity_avg=obs.get('humidity_avg'),
            humidity_high=obs.get('humidity_high'),
            humidity_low=obs.get('humidity_low'),
            precip_rate=obs.get('precip_rate', 0) or 0,
            precip_total=obs.get('precip_total', 0) or 0,
            windspeed_avg=obs.get('windspeed_avg'),
            windspeed_high=obs.get('windspeed_high'),
            winddir_avg=obs.get('winddir_avg'),
            pressure_max=obs.get('pressure_max'),
            pressure_min=obs.get('pressure_min'),
            solar_radiation_high=obs.get('solar_radiation_high'),
            uv_high=obs.get('uv_high'),
        )
        saved_count += 1
    
    return saved_count
