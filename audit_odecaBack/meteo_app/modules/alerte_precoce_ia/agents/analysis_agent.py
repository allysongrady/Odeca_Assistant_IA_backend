"""
Risk Analysis Agent - AI-powered flood risk assessment
Simplified for Mediabox integration
"""
from typing import List, Dict, Any
import json
import re
from openai import OpenAI
from django.conf import settings
from alerte_precoce_ia.models import RiskAssessment
from alerte_precoce_ia.model.flood_risk_model import FloodRiskModel


class RiskAnalysisAgent:
    """
    Agent for analyzing flood risks using AI and ML models.
    Processes zone data dictionaries and generates risk assessments.
    """
    
    def __init__(self):
        self.ml_model = FloodRiskModel()
        self.client = OpenAI(api_key=settings.OPENAI_API_KEY) if settings.OPENAI_API_KEY else None
        self.model = settings.OPENAI_MODEL
    
    def analyze_zones(self, zone_data_list: List[Dict[str, Any]]) -> List[RiskAssessment]:
        """
        Analyze a list of zones and return risk assessments.
        
        Args:
            zone_data_list: List of zone data dictionaries with keys:
                - zone_id: str
                - pluie_mm_24h: float
                - niveau_riviere_m: float
                - pente_moyenne: float (optional)
                - population: int (optional)
                - infrastructures_critiques: int (optional)
                - incidents_historiques: int (optional)
        
        Returns:
            List of RiskAssessment model instances (saved to DB)
        """
        if not self.client:
            raise ValueError("OpenAI API key not configured")
        
        # Prepare data with ML scores
        zones_payload = []
        for zone_data in zone_data_list:
            # Calculate ML score
            ml_score = self._calculate_ml_score(zone_data)
            
            zone_dict = {
                'zone_id': zone_data['zone_id'],
                'pluie_mm_24h': float(zone_data['pluie_mm_24h']),
                'niveau_riviere_m': float(zone_data['niveau_riviere_m']),
                'pente_moyenne': float(zone_data.get('pente_moyenne', 5.0)),
                'population': int(zone_data.get('population', 30000)),
                'infrastructures_critiques': int(zone_data.get('infrastructures_critiques', 10)),
                'incidents_historiques': int(zone_data.get('incidents_historiques', 3)),
                'ml_score': float(ml_score),
            }
            zones_payload.append(zone_dict)
        
        # Create AI prompt
        system_prompt = self._build_system_prompt()
        user_prompt = self._build_user_prompt(zones_payload)
        
        # Call OpenAI API
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.2,
        )
        
        raw_response = response.choices[0].message.content or ""
        
        # Parse JSON response
        assessments_data = self._parse_ai_response(raw_response)
        
        # Create and save RiskAssessment instances
        assessments = []
        for zone_data, assessment_dict in zip(zone_data_list, assessments_data):
            assessment = RiskAssessment.objects.create(
                zone_id=zone_data['zone_id'],
                zone_name=zone_data.get('station_name', zone_data['zone_id']),
                pluie_mm_24h=zone_data['pluie_mm_24h'],
                niveau_riviere_m=zone_data['niveau_riviere_m'],
                score=float(assessment_dict['score']),
                level=assessment_dict['level'],
                explanation=assessment_dict['explanation'],
            )
            assessments.append(assessment)
        
        return assessments
    
    def _calculate_ml_score(self, zone_data: Dict[str, Any]) -> float:
        """
        Calculate ML-based risk score.
        
        Args:
            zone_data: Zone data dictionary
        
        Returns:
            Risk score between 0 and 1
        """
        # Simple heuristic model based on key factors
        pluie = zone_data.get('pluie_mm_24h', 0)
        riviere = zone_data.get('niveau_riviere_m', 0)
        pente = zone_data.get('pente_moyenne', 5)
        incidents = zone_data.get('incidents_historiques', 3)
        
        # Normalize factors
        rain_score = min(pluie / 100.0, 1.0)  # 100mm = max
        river_score = min(riviere / 5.0, 1.0)  # 5m = max
        slope_score = min(pente / 15.0, 1.0)  # 15 degrees = max
        history_score = min(incidents / 10.0, 1.0)  # 10 incidents = max
        
        # Weighted average
        score = (
            rain_score * 0.35 +
            river_score * 0.30 +
            slope_score * 0.15 +
            history_score * 0.20
        )
        
        return min(max(score, 0.0), 1.0)
    
    @staticmethod
    def _build_system_prompt() -> str:
        """Build the system prompt for AI analysis"""
        return (
            "Tu es un expert burundais en gestion des risques de catastrophes pour la Plateforme "
            "Nationale d'Alerte Precoce et de Gestion des Catastrophes de la Republique du Burundi. "
            "Les zones correspondent a des entites administratives burundaises "
            "(province, commune, zone, colline ou bassin versant).\n\n"
            "A partir de donnees simples par zone (pluie sur 24h, niveau de riviere/lac, pente, "
            "population, infrastructures critiques, historique d'incidents) et d'un score ML pre-calcule "
            "(champ ml_score entre 0 et 1), tu dois evaluer le "
            "risque d'INONDATION (debordement de rivieres, crues, inondations liees au lac, ruissellement intense).\n\n"
            "Pour chaque zone, tu dois renvoyer un JSON strict avec la forme :\n"
            "[\n"
            "  {\n"
            "    \"zone_id\": \"...\",\n"
            "    \"risk_type\": \"INONDATION\",\n"
            "    \"score\": nombre entre 0 et 1,\n"
            "    \"level\": \"FAIBLE\" | \"MODERE\" | \"ELEVE\" | \"CRITIQUE\",\n"
            "    \"explanation\": \"texte court\"\n"
            "  },\n"
            "  ...\n"
            "]\n\n"
            "Les niveaux sont definis ainsi (indicatif, pour le contexte burundais) :\n"
            "- FAIBLE : score < 0.25\n"
            "- MODERE : 0.25 <= score < 0.5\n"
            "- ELEVE : 0.5 <= score < 0.75\n"
            "- CRITIQUE : score >= 0.75\n\n"
            "Utilise le champ ml_score comme base principale pour le champ \"score\" de sortie "
            "(en l'ajustant legerement si besoin), afin de garder la coherence avec le modele "
            "de machine learning interne.\n"
            "Si tu ne connais pas une zone ou un toponyme, ne fais aucune supposition : "
            "base-toi strictement sur les donnees numeriques fournies et explique en une ou deux phrases "
            "les principaux facteurs (pluie, niveau d'eau, population exposee, incidents passes)."
        )
    
    @staticmethod
    def _build_user_prompt(zones_payload: List[dict]) -> str:
        """Build the user prompt with zone data"""
        return (
            "Voici les donnees des zones au format JSON (liste Python de dictionnaires). "
            "Analyse uniquement le risque d'inondation pour chaque zone et renvoie "
            "UNIQUEMENT un JSON valide, sans texte autour.\n\n"
            f"{zones_payload}"
        )
    
    @staticmethod
    def _parse_ai_response(raw_response: str) -> List[dict]:
        """Parse and clean AI response to extract JSON"""
        cleaned = raw_response.strip()
        
        # Remove markdown code blocks if present
        if cleaned.startswith("```"):
            cleaned = re.sub(r"^```[a-zA-Z0-9]*\s*", "", cleaned)
            if cleaned.endswith("```"):
                cleaned = cleaned[:-3].strip()
        
        try:
            data = json.loads(cleaned)
            return data
        except json.JSONDecodeError as e:
            raise RuntimeError(f"AI response is not valid JSON: {raw_response}") from e
