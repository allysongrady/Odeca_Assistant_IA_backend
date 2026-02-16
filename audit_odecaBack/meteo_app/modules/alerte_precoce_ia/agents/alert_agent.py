"""
Early Warning Alert Agent - AI-powered message generation
Simplified for Mediabox integration
"""
import json
import re
import logging
from openai import OpenAI
from django.conf import settings
from alerte_precoce_ia.models import RiskAssessment, AlertDecision

logger = logging.getLogger(__name__)


class AlertProposal:
    """
    Simple alert proposal class (not a database model).
    Used to pass alert data between agents.
    """
    def __init__(self, decision: AlertDecision, alert_level: str, message_fr: str, statut: str = 'PROPOSEE'):
        self.decision = decision
        self.alert_level = alert_level
        self.message_fr = message_fr
        self.statut = statut
    
    def save(self):
        """Update the decision with the alert message"""
        self.decision.message_fr = self.message_fr
        self.decision.save()


class EarlyWarningAgent:
    """
    Agent for generating alert messages using AI.
    Transforms risk levels into alert proposals with messages.
    """
    
    def __init__(self):
        self.client = OpenAI(api_key=settings.OPENAI_API_KEY) if settings.OPENAI_API_KEY else None
        self.model = settings.OPENAI_MODEL
    
    def propose_alert(self, assessment: RiskAssessment, decision: AlertDecision) -> AlertProposal:
        """
        Generate an alert proposal with AI-generated message.
        
        Args:
            assessment: RiskAssessment instance
            decision: AlertDecision instance
        
        Returns:
            AlertProposal instance
        """
        if not self.client:
            # If no OpenAI key, use the decision's message
            return AlertProposal(
                decision=decision,
                alert_level=decision.alert_level,
                message_fr=decision.message_fr,
                statut='VALIDEE'
            )
        
        alert_level = decision.alert_level
        
        system_prompt = self._build_system_prompt()
        user_prompt = self._build_user_prompt(assessment, alert_level)
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                temperature=0.3,
            )
            
            raw_response = response.choices[0].message.content or ""
            message_data = self._parse_ai_response(raw_response)
            message_fr = message_data.get('message_fr', decision.message_fr)
        except Exception as e:
            logger.error(f"Error generating AI message: {e}")
            message_fr = decision.message_fr
        
        # Create alert proposal
        alert_proposal = AlertProposal(
            decision=decision,
            alert_level=alert_level,
            message_fr=message_fr,
            statut='VALIDEE'
        )
        
        return alert_proposal
    
    @staticmethod
    def _build_system_prompt() -> str:
        """Build the system prompt for AI message generation"""
        return (
            "Tu es un expert en communication de crise pour la Protection Civile du Burundi. "
            "Tu dois rediger des messages d'alerte clairs et concis pour la population.\n\n"
            "Reponds UNIQUEMENT avec un JSON contenant:\n"
            "{\n"
            "  \"message_fr\": \"Message d'alerte en francais\"\n"
            "}\n\n"
            "Le message doit:\n"
            "- Etre court (max 280 caracteres pour SMS)\n"
            "- Etre clair et comprehensible par tous\n"
            "- Inclure le niveau d'alerte\n"
            "- Donner des consignes simples\n"
            "- Mentionner la zone concernee"
        )
    
    @staticmethod
    def _build_user_prompt(assessment: RiskAssessment, alert_level: str) -> str:
        """Build the user prompt with assessment details"""
        return (
            f"Zone: {assessment.zone_id}\n"
            f"Niveau de risque: {assessment.level}\n"
            f"Score: {assessment.score:.2f}\n"
            f"Niveau d'alerte: {alert_level}\n"
            f"Explication: {assessment.explanation}\n\n"
            f"Redige un message d'alerte pour ce niveau {alert_level}."
        )
    
    @staticmethod
    def _parse_ai_response(raw_response: str) -> dict:
        """Parse and clean AI response to extract JSON"""
        cleaned = raw_response.strip()
        
        # Remove markdown code blocks if present
        if cleaned.startswith("```"):
            cleaned = re.sub(r"^```[a-zA-Z0-9]*\s*", "", cleaned)
            if cleaned.endswith("```"):
                cleaned = cleaned[:-3].strip()
        
        try:
            return json.loads(cleaned)
        except json.JSONDecodeError:
            return {"message_fr": cleaned}
