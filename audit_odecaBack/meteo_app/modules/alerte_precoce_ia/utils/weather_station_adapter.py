"""
Enhanced Weather Station Adapter for Mediabox API
Handles nested station_id structure with province/commune/zone/colline IDs
"""
from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta
from django.utils import timezone


class MediaboxWeatherAdapter:
    """
    Adapter for Mediabox weather station API (https://apps.mediabox.bi:8030/meteo/)
    
    Handles the nested station_id structure with geographic hierarchies:
    - province_id
    - commune_id  
    - zone_id
    - colline_id
    """
    
    # Zone characteristics by administrative IDs
    # Format: zone_id -> characteristics
    ZONE_CHARACTERISTICS = {
        338: {  # Zone from IBUJUM4 station
            'name': 'BUJUMBURA_ZONE_338',
            'pente_moyenne': 5.0,
            'population': 50000,
            'infrastructures_critiques': 15,
            'incidents_historiques': 5,
        },
        # Add more zones as you deploy stations
    }
    
    # Province-level characteristics (fallback)
    PROVINCE_CHARACTERISTICS = {
        3: {  # Province 3 (Bujumbura?)
            'name': 'PROVINCE_3',
            'pente_moyenne': 6.0,
            'population': 200000,
            'infrastructures_critiques': 30,
            'incidents_historiques': 10,
        },
    }
    
    # Commune-level characteristics (optional)
    COMMUNE_CHARACTERISTICS = {
        133: {  # Commune 133
            'name': 'COMMUNE_133',
            'pente_moyenne': 5.5,
            'population': 80000,
            'infrastructures_critiques': 20,
            'incidents_historiques': 7,
        },
    }
    
    # River level base by zone (in meters)
    BASE_RIVER_LEVELS = {
        338: 1.8,  # Base level for zone 338
        # Add more zones
    }
    
    @staticmethod
    def fahrenheit_to_celsius(temp_f: float) -> float:
        """Convert Fahrenheit to Celsius"""
        return (temp_f - 32) * 5 / 9
    
    @staticmethod
    def inches_to_mm(inches: float) -> float:
        """Convert inches to millimeters"""
        return inches * 25.4
    
    def extract_station_info(self, observation: Dict[str, Any]) -> Dict[str, Any]:
        """
        Extract station information from nested structure.
        
        Args:
            observation: Single observation with nested station_id
        
        Returns:
            Dictionary with flattened station info
        """
        station = observation.get('station_id', {})
        
        # Handle both nested object and simple string
        if isinstance(station, dict):
            return {
                'station_id': station.get('station_id', 'UNKNOWN'),
                'station_name': station.get('nom', ''),
                'description': station.get('description', ''),
                'latitude': station.get('latitude'),
                'longitude': station.get('longitude'),
                'province_id': station.get('province_id'),
                'commune_id': station.get('commune_id'),
                'zone_id': station.get('zone_id'),
                'colline_id': station.get('colline_id'),
                'contact_name': f"{station.get('personne_prenom', '')} {station.get('persone_nom', '')}".strip(),
                'contact_email': station.get('personne_email', ''),
                'contact_tel': station.get('personne_tel', ''),
            }
        else:
            # Simple string station_id (fallback)
            return {
                'station_id': str(station),
                'station_name': '',
                'province_id': None,
                'commune_id': None,
                'zone_id': None,
                'colline_id': None,
            }
    
    def get_zone_characteristics(
        self, 
        zone_id: Optional[int], 
        commune_id: Optional[int],
        province_id: Optional[int]
    ) -> Dict[str, Any]:
        """
        Get zone characteristics with fallback hierarchy.
        
        Priority: zone_id > commune_id > province_id > default
        
        Args:
            zone_id: Administrative zone ID
            commune_id: Commune ID (fallback)
            province_id: Province ID (second fallback)
        
        Returns:
            Zone characteristics dictionary
        """
        # Try zone level first
        if zone_id and zone_id in self.ZONE_CHARACTERISTICS:
            return self.ZONE_CHARACTERISTICS[zone_id]
        
        # Try commune level
        if commune_id and commune_id in self.COMMUNE_CHARACTERISTICS:
            return self.COMMUNE_CHARACTERISTICS[commune_id]
        
        # Try province level
        if province_id and province_id in self.PROVINCE_CHARACTERISTICS:
            return self.PROVINCE_CHARACTERISTICS[province_id]
        
        # Default characteristics
        return {
            'name': f'ZONE_{zone_id or commune_id or province_id or "UNKNOWN"}',
            'pente_moyenne': 5.0,
            'population': 30000,
            'infrastructures_critiques': 10,
            'incidents_historiques': 3,
        }
    
    def create_zone_identifier(
        self,
        station_info: Dict[str, Any]
    ) -> str:
        """
        Create a unique zone identifier from geographic IDs.
        
        Format: ZONE_ID_338 or COMMUNE_ID_133 or PROVINCE_ID_3
        
        Args:
            station_info: Station information dict
        
        Returns:
            Unique zone identifier string
        """
        zone_id = station_info.get('zone_id')
        commune_id = station_info.get('commune_id')
        province_id = station_info.get('province_id')
        
        if zone_id:
            return f"ZONE_ID_{zone_id}"
        elif commune_id:
            return f"COMMUNE_ID_{commune_id}"
        elif province_id:
            return f"PROVINCE_ID_{province_id}"
        else:
            return station_info.get('station_id', 'UNKNOWN_ZONE')
    
    def calculate_24h_rainfall(
        self, 
        observations: List[Dict[str, Any]]
    ) -> float:
        """
        Calculate total rainfall over last 24 hours.
        
        Args:
            observations: List of observations (sorted newest first)
        
        Returns:
            Total rainfall in mm
        """
        if not observations:
            return 0.0
        
        # Get the most recent observation's total
        # (precip_total is cumulative from station reset)
        latest_precip = observations[0].get('precip_total', 0) or 0
        
        # Convert inches to mm
        return self.inches_to_mm(latest_precip)
    
    def estimate_river_level(
        self,
        rainfall_mm: float,
        zone_id: Optional[int],
        precip_rate: float = 0
    ) -> float:
        """
        Estimate river level based on rainfall.
        
        Args:
            rainfall_mm: Total rainfall in mm
            zone_id: Zone ID
            precip_rate: Current precipitation rate (mm/hr)
        
        Returns:
            Estimated river level in meters
        """
        # Get base level for zone
        base_level = self.BASE_RIVER_LEVELS.get(zone_id, 1.5)
        
        # Simple hydrological model
        # Each 20mm of rain raises river by 0.2m
        rain_contribution = (rainfall_mm / 20.0) * 0.2
        
        # Current rain rate effect (rapid response)
        rate_contribution = precip_rate * 0.1
        
        return base_level + rain_contribution + rate_contribution
    
    def transform_observation_to_zone_data(
        self,
        observation: Dict[str, Any],
        all_observations: Optional[List[Dict[str, Any]]] = None
    ) -> Dict[str, Any]:
        """
        Transform Mediabox observation to flood risk analysis format.
        
        Args:
            observation: Single weather observation
            all_observations: All recent observations for context
        
        Returns:
            Zone data dictionary for flood risk analysis
        """
        # Extract station information
        station_info = self.extract_station_info(observation)
        
        # Get geographic IDs
        zone_id = station_info.get('zone_id')
        commune_id = station_info.get('commune_id')
        province_id = station_info.get('province_id')
        
        # Create zone identifier
        zone_identifier = self.create_zone_identifier(station_info)
        
        # Get zone characteristics
        zone_chars = self.get_zone_characteristics(
            zone_id, 
            commune_id, 
            province_id
        )
        
        # Calculate 24h rainfall
        if all_observations:
            rainfall_24h = self.calculate_24h_rainfall(all_observations)
        else:
            rainfall_24h = self.calculate_24h_rainfall([observation])
        
        # Get current precipitation rate
        precip_rate_inches = observation.get('precip_rate', 0) or 0
        precip_rate_mm = self.inches_to_mm(precip_rate_inches)
        
        # Estimate river level
        river_level = self.estimate_river_level(
            rainfall_24h,
            zone_id,
            precip_rate_mm
        )
        
        # Get weather metrics
        temp_f = observation.get('temp_avg', 80) or 80
        humidity = observation.get('humidity_avg', 70) or 70
        
        return {
            # Required flood risk analysis fields
            'zone_id': zone_identifier,
            'pluie_mm_24h': rainfall_24h,
            'niveau_riviere_m': river_level,
            'pente_moyenne': zone_chars['pente_moyenne'],
            'population': zone_chars['population'],
            'infrastructures_critiques': zone_chars['infrastructures_critiques'],
            'incidents_historiques': zone_chars['incidents_historiques'],
            
            # Metadata for tracking
            'station_id': station_info['station_id'],
            'station_name': station_info['station_name'],
            'observation_time': observation.get('obs_time_local'),
            'epoch': observation.get('epoch'),
            
            # Geographic IDs
            'province_id': province_id,
            'commune_id': commune_id,
            'admin_zone_id': zone_id,  # Renamed to avoid confusion
            'colline_id': station_info.get('colline_id'),
            
            # Additional weather data
            'temperature_c': self.fahrenheit_to_celsius(temp_f),
            'humidity': humidity,
            'precip_rate_mm': precip_rate_mm,
            
            # Contact info
            'contact_name': station_info.get('contact_name', ''),
            'contact_email': station_info.get('contact_email', ''),
            'contact_tel': station_info.get('contact_tel', ''),
            
            # Location
            'latitude': station_info.get('latitude'),
            'longitude': station_info.get('longitude'),
        }
    
    def transform_mediabox_response(
        self,
        api_response: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """
        Transform complete Mediabox API response.
        
        Args:
            api_response: Complete API response with 'results' key
        
        Returns:
            List of zone data dictionaries for flood analysis
        """
        results = api_response.get('results', [])
        
        if not results:
            return []
        
        # Group observations by station
        stations_data = {}
        for obs in results:
            station_info = self.extract_station_info(obs)
            station_id = station_info['station_id']
            
            if station_id not in stations_data:
                stations_data[station_id] = []
            stations_data[station_id].append(obs)
        
        # Transform each station's data
        zone_data_list = []
        for station_id, observations in stations_data.items():
            # Use most recent observation
            latest_obs = observations[0]
            
            # Transform to zone data
            zone_data = self.transform_observation_to_zone_data(
                latest_obs,
                observations
            )
            zone_data_list.append(zone_data)
        
        return zone_data_list


def fetch_and_analyze_mediabox_data(api_url: str = None) -> Dict[str, Any]:
    """
    Fetch data from Mediabox API and run flood risk analysis.
    
    Args:
        api_url: Mediabox API URL (default: production URL)
    
    Returns:
        Analysis results with alerts
    """
    import requests
    from alerte_precoce_ia.agents.orchestrator import OrchestrateurPrincipal
    
    if api_url is None:
        api_url = "https://apps.mediabox.bi:8030/meteo/meteo_weather_observation/?format=json"
    
    # Fetch weather data
    response = requests.get(api_url, verify=False)  # Note: verify=False for self-signed certs
    weather_data = response.json()
    
    # Transform data
    adapter = MediaboxWeatherAdapter()
    zones_data = adapter.transform_mediabox_response(weather_data)
    
    # Run flood risk analysis
    orchestrator = OrchestrateurPrincipal()
    result = orchestrator.run_pipeline(zones_data=zones_data)
    
    return result


# Example Django management command
"""
# Save as: management/commands/check_mediabox_weather.py

from django.core.management.base import BaseCommand
from utils.mediabox_weather_adapter import fetch_and_analyze_mediabox_data

class Command(BaseCommand):
    help = 'Fetch Mediabox weather data and check for flood risks'
    
    def handle(self, *args, **options):
        self.stdout.write('Fetching weather data from Mediabox...')
        
        result = fetch_and_analyze_mediabox_data()
        
        self.stdout.write(f'Analyzed {len(result["assessments"])} zones')
        self.stdout.write(f'Generated {len(result["alerts"])} alerts')
        
        for alert in result['alerts']:
            zone = alert.decision.assessment.zone_data.zone.zone_id
            level = alert.alert_level
            self.stdout.write(
                self.style.WARNING(f'ALERT: {zone} - {level}')
            )
"""