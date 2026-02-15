"""
Analyseur automatique des risques d'inondation
Surveillance automatique avec l'API Mediabox
"""
import threading
import time
import logging
from datetime import datetime
from typing import Dict, Any, List, Optional
from django.utils import timezone
from django.db import transaction

logger = logging.getLogger(__name__)


class AutoAnalyzer:
    """
    Analyseur automatique qui tourne en arrière-plan
    Récupère les données de Mediabox et analyse les risques
    """
    
    _instance = None
    
    @classmethod
    def get_instance(cls):
        """Récupère l'instance unique de l'analyseur"""
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance
    
    def __init__(self):
        self.interval = 300  # 5 minutes par défaut
        self.is_running = False
        self.thread: Optional[threading.Thread] = None
        self.stats = {
            'total_runs': 0,
            'total_assessments': 0,
            'total_alerts': 0,
            'last_run': None,
            'last_run_status': None,
            'errors': []
        }
        
    def start(self, interval: int = 300):
        """Démarre le thread d'analyse en arrière-plan"""
        if self.is_running:
            logger.warning("L'analyseur est déjà en cours d'exécution")
            return
        
        self.interval = interval
        self.is_running = True
        self.thread = threading.Thread(target=self._run_loop, daemon=True)
        self.thread.start()
        logger.info(f"Analyseur automatique démarré (intervalle: {self.interval}s)")
        
    def stop(self):
        """Arrête l'analyseur"""
        self.is_running = False
        if self.thread:
            self.thread.join(timeout=10)
        logger.info("Analyseur automatique arrêté")
    
    def _run_loop(self):
        """Boucle principale d'analyse"""
        while self.is_running:
            try:
                # Exécuter l'analyse
                result = self.analyze_now()
                
                # Mettre à jour les statistiques
                self.stats['total_runs'] += 1
                self.stats['total_assessments'] += result.get('assessments', 0)
                self.stats['total_alerts'] += result.get('alerts', 0)
                self.stats['last_run'] = timezone.now()
                self.stats['last_run_status'] = 'success'
                
                # Mettre à jour le statut en base
                self._update_surveillance_status(success=True)
                
                # Log success
                self._log('INFO', 'SURVEILLANCE', f"Analyse automatique réussie: {result.get('assessments', 0)} zones, {result.get('alerts', 0)} alertes")
                
                logger.info(f"Analyse automatique réussie: {result}")
                
            except Exception as e:
                logger.error(f"Erreur lors de l'analyse: {str(e)}", exc_info=True)
                self.stats['last_run_status'] = 'error'
                self.stats['errors'].append({
                    'time': timezone.now().isoformat(),
                    'error': str(e)
                })
                # Garder seulement les 10 dernières erreurs
                self.stats['errors'] = self.stats['errors'][-10:]
                
                self._update_surveillance_status(success=False, error=str(e))
                
                # Log error
                self._log('ERROR', 'SURVEILLANCE', f"Erreur lors de l'analyse: {str(e)}")
            
            # Attendre l'intervalle spécifié
            for _ in range(self.interval):
                if not self.is_running:
                    break
                time.sleep(1)
    
    def _update_surveillance_status(self, success: bool, error: str = ''):
        """Met à jour le statut de surveillance en base"""
        try:
            from .models import SurveillanceStatus
            sv_status = SurveillanceStatus.get_status()
            sv_status.last_check = timezone.now()
            if success:
                sv_status.last_success = timezone.now()
            sv_status.last_error = error
            sv_status.total_checks = self.stats['total_runs']
            sv_status.total_alerts = self.stats['total_alerts']
            sv_status.save()
        except Exception as e:
            logger.error(f"Erreur mise à jour statut: {e}")
    
    def _log(self, level: str, module: str, message: str, zone_id: str = '', details: dict = None):
        """Create a system log entry"""
        try:
            from .models import SystemLog
            SystemLog.log(level, module, message, zone_id=zone_id, details=details)
        except Exception as e:
            logger.error(f"Erreur création log: {e}")
    
    def analyze_now(self) -> Dict[str, Any]:
        """
        Exécute une analyse immédiate avec les données Mediabox
        
        Returns:
            Dictionnaire avec les résultats
        """
        from .data_providers import fetch_mediabox_data
        from .models import RiskAssessment, AlertDecision
        
        # Récupérer les données Mediabox
        zones_data = fetch_mediabox_data()
        
        if not zones_data:
            logger.info("Aucune donnée à analyser")
            return {'assessments': 0, 'alerts': 0}
        
        # Analyser avec l'IA
        assessments_count = 0
        alerts_count = 0
        diffusions_count = 0
        
        for zone_data in zones_data:
            try:
                result = self._analyze_zone(zone_data)
                if result:
                    assessments_count += 1
                    if result.get('should_alert'):
                        alerts_count += 1
                        self._log('WARNING', 'ANALYSIS', f"ALERTE {result.get('alert_level')} pour {zone_data.get('zone_id')}", 
                                  zone_id=zone_data.get('zone_id'), details=result)
                    else:
                        self._log('INFO', 'ANALYSIS', f"Zone {zone_data.get('zone_id')} analysée - Risque {result.get('level')}",
                                  zone_id=zone_data.get('zone_id'), details=result)
                    diffusions_count += result.get('diffusions', 0)
            except Exception as e:
                logger.error(f"Erreur analyse zone {zone_data.get('zone_id')}: {e}")
                self._log('ERROR', 'ANALYSIS', f"Erreur analyse zone {zone_data.get('zone_id')}: {str(e)}",
                          zone_id=zone_data.get('zone_id'))
        
        return {
            'assessments': assessments_count,
            'alerts': alerts_count,
            'diffusions': diffusions_count,
            'timestamp': timezone.now().isoformat()
        }
    
    def _analyze_zone(self, zone_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Analyse une zone et crée les enregistrements
        
        Args:
            zone_data: Données de la zone
        
        Returns:
            Résultat de l'analyse
        """
        from alerte_precoce_ia.agents.orchestrator import OrchestrateurPrincipal
        from .models import RiskAssessment, AlertDecision
        
        # Préparer les données pour l'orchestrateur
        orchestrator_input = {
            'zone_id': zone_data['zone_id'],
            'pluie_mm_24h': zone_data['pluie_mm_24h'],
            'niveau_riviere_m': zone_data['niveau_riviere_m'],
            'pente_moyenne': zone_data.get('pente_moyenne', 5.0),
            'population': zone_data.get('population', 30000),
            'infrastructures_critiques': zone_data.get('infrastructures_critiques', 10),
            'incidents_historiques': zone_data.get('incidents_historiques', 3),
            'station_name': zone_data.get('station_name', ''),
        }
        
        # Exécuter le pipeline IA
        orchestrator = OrchestrateurPrincipal()
        
        with transaction.atomic():
            result = orchestrator.run_pipeline(zones_data=[orchestrator_input])
        
        # Retourner les résultats
        if result.get('assessments'):
            assessment = result['assessments'][0]
            
            if result.get('decisions'):
                decision = result['decisions'][0]
                return {
                    'zone_id': zone_data['zone_id'],
                    'score': assessment.score,
                    'level': assessment.level,
                    'should_alert': decision.should_alert,
                    'alert_level': decision.alert_level,
                    'diffusions': len(result.get('diffusions', []))
                }
            
            return {
                'zone_id': zone_data['zone_id'],
                'score': assessment.score,
                'level': assessment.level,
                'should_alert': False,
                'diffusions': 0
            }
        
        return None
    
    def get_status(self) -> Dict[str, Any]:
        """Retourne le statut actuel de l'analyseur"""
        from datetime import timedelta
        
        next_run = None
        if self.stats['last_run']:
            next_run = self.stats['last_run'] + timedelta(seconds=self.interval)
        
        return {
            'is_running': self.is_running,
            'interval': self.interval,
            'runs': self.stats['total_runs'],
            'total_assessments': self.stats['total_assessments'],
            'total_alerts': self.stats['total_alerts'],
            'last_run': self.stats['last_run'].isoformat() if self.stats['last_run'] else None,
            'last_run_status': self.stats['last_run_status'],
            'next_run': next_run.isoformat() if next_run else None,
            'errors_count': len(self.stats['errors']),
            'recent_errors': self.stats['errors'][-3:]
        }
