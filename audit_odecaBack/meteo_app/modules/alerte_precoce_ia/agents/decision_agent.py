"""
Alert Decision Agent - Decides when to trigger alerts
Simplified for Mediabox integration
"""
from typing import List
from alerte_precoce_ia.models import RiskAssessment, AlertDecision


class AlertDecisionAgent:
    """
    Agent for making alert decisions based on risk assessments.
    
    - Receives risk assessments
    - Applies decision logic (adaptable to Burundi context)
    - Produces alert recommendations
    """
    
    def decide_alerts(self, assessments: List[RiskAssessment]) -> List[AlertDecision]:
        """
        Generate alert decisions for risk assessments.
        
        Args:
            assessments: List of RiskAssessment instances
        
        Returns:
            List of AlertDecision instances (saved to DB)
        """
        decisions = []
        
        for assessment in assessments:
            # Simple logic: alert from MODERE level, strong insistence for ELEVE/CRITIQUE
            if assessment.level in ("ELEVE", "CRITIQUE"):
                should_alert = True
            elif assessment.level == "MODERE":
                should_alert = True
            else:
                should_alert = False
            
            # Map risk level to alert level
            alert_level_map = {
                "FAIBLE": "VERT",
                "MODERE": "JAUNE",
                "ELEVE": "ORANGE",
                "CRITIQUE": "ROUGE",
            }
            alert_level = alert_level_map.get(assessment.level, "VERT")
            
            # Build justification message
            justification = self._build_message(assessment, alert_level, should_alert)
            
            # Create and save decision
            decision = AlertDecision.objects.create(
                assessment=assessment,
                alert_level=alert_level,
                should_alert=should_alert,
                message_fr=justification,
            )
            decisions.append(decision)
        
        return decisions
    
    def _build_message(self, assessment: RiskAssessment, alert_level: str, should_alert: bool) -> str:
        """Build alert message in French"""
        zone = assessment.zone_id
        level = assessment.level
        score = assessment.score
        
        if should_alert:
            if alert_level == "ROUGE":
                return (
                    f"ALERTE ROUGE - {zone}: Risque CRITIQUE d'inondation (score: {score:.2f}). "
                    f"Evacuation immediate recommandee. {assessment.explanation}"
                )
            elif alert_level == "ORANGE":
                return (
                    f"ALERTE ORANGE - {zone}: Risque ELEVE d'inondation (score: {score:.2f}). "
                    f"Preparez-vous a evacuer. {assessment.explanation}"
                )
            else:  # JAUNE
                return (
                    f"ALERTE JAUNE - {zone}: Risque MODERE d'inondation (score: {score:.2f}). "
                    f"Soyez vigilants. {assessment.explanation}"
                )
        else:
            return (
                f"INFO VERTE - {zone}: Risque FAIBLE d'inondation (score: {score:.2f}). "
                f"Pas d'action requise. {assessment.explanation}"
            )
    
    # Alias for backward compatibility
    @property
    def recommended_alert_level(self):
        return self.alert_level
    
    @property
    def justification(self):
        return self.message_fr
