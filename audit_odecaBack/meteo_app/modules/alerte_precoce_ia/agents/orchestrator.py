"""
Orchestrator - Fully Automated AI Pipeline
Coordinates all agents for automated flood risk alerts
Simplified for Mediabox integration
"""
from typing import List, Dict, Any
from django.db import transaction
from alerte_precoce_ia.models import RiskAssessment, AlertDecision
from alerte_precoce_ia.agents.analysis_agent import RiskAnalysisAgent
from alerte_precoce_ia.agents.decision_agent import AlertDecisionAgent
from alerte_precoce_ia.agents.alert_agent import EarlyWarningAgent
from alerte_precoce_ia.agents.routing_agent import RoutingAgent


class OrchestrateurPrincipal:
    """
    Main orchestrator for the automated alert system.
    
    Fully automated workflow:
    1. AI analyzes risks and recommends alerts
    2. AI generates alert messages
    3. System creates routing plans
    
    No human validation required - AI handles everything.
    """
    
    def __init__(self):
        self.risk_agent = RiskAnalysisAgent()
        self.decision_agent = AlertDecisionAgent()
        self.message_agent = EarlyWarningAgent()
        self.routing_agent = RoutingAgent()
    
    @transaction.atomic
    def run_pipeline(self, zones_data: List[Dict[str, Any]], auto_validate: bool = True) -> dict:
        """
        Run the complete pipeline with AI handling all decisions.
        
        Args:
            zones_data: List of zone data dictionaries with keys:
                - zone_id: str
                - pluie_mm_24h: float
                - niveau_riviere_m: float
                - pente_moyenne: float (optional, default 5.0)
                - population: int (optional, default 30000)
                - infrastructures_critiques: int (optional, default 10)
                - incidents_historiques: int (optional, default 3)
            auto_validate: If True (default), AI handles everything automatically
        
        Returns:
            Dictionary with pipeline results
        """
        # Step 1: AI Risk Analysis
        assessments = self.risk_agent.analyze_zones(zones_data)
        
        # Step 2: AI Alert Decisions
        decisions = self.decision_agent.decide_alerts(assessments)
        
        # Step 3: AI Message Generation (fully automated)
        alerts = []
        diffusions = []
        
        for decision in decisions:
            if not decision.should_alert:
                continue
            
            assessment = decision.assessment
            
            # AI generates alert message
            alert = self.message_agent.propose_alert(assessment, decision)
            alert.alert_level = decision.alert_level
            alert.statut = 'VALIDEE'  # Auto-validated by AI
            alert.save()
            alerts.append(alert)
            
            # Step 4: Create routing/diffusion plan
            routing = self.routing_agent.build_routing_plan(decision)
            diffusions.extend(routing)
        
        return {
            'assessments': assessments,
            'decisions': decisions,
            'alerts': alerts,
            'diffusions': diffusions,
        }
    
    def process_feedback(self, events: List) -> dict:
        """
        Process feedback events for continuous improvement.
        
        Args:
            events: List of FeedbackEvent instances
        
        Returns:
            Feedback summary dictionary
        """
        from alerte_precoce_ia.agents.feedback_agent import FeedbackAgent
        feedback_agent = FeedbackAgent()
        return feedback_agent.summarize_feedback(events)


# Backward compatibility alias
OrchestrateurWithExpertValidation = OrchestrateurPrincipal
