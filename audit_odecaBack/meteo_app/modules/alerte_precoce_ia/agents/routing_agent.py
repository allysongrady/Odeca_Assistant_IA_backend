"""
Routing Agent - Multi-channel alert dissemination
Simplified for Mediabox integration
"""
from typing import List, Dict, Any
from alerte_precoce_ia.models import AlertDecision, AlertDiffusion


class RoutingAgent:
    """
    Agent for building multi-channel routing plans.
    
    - Receives alert decision
    - Defines which channels to use (SMS, email, mobile app, dashboard, radio)
    - Creates diffusion records
    """
    
    def build_routing_plan(self, decision: AlertDecision) -> List[AlertDiffusion]:
        """
        Build routing plan with diffusion records for each channel.
        
        Args:
            decision: AlertDecision instance
        
        Returns:
            List of AlertDiffusion instances (saved to DB)
        """
        zone_id = decision.assessment.zone_id
        alert_level = decision.alert_level
        message = decision.message_fr
        
        # Determine channels based on alert level
        channels = self._get_channels_for_level(alert_level)
        
        # Create diffusions
        diffusions = []
        for channel in channels:
            diffusion = AlertDiffusion.objects.create(
                decision=decision,
                channel=channel,
                sent=False
            )
            diffusions.append(diffusion)
        
        return diffusions
    
    def _get_channels_for_level(self, alert_level: str) -> List[str]:
        """
        Get distribution channels based on alert level.
        
        Args:
            alert_level: Alert level (VERT, JAUNE, ORANGE, ROUGE)
        
        Returns:
            List of channel names
        """
        if alert_level == "ROUGE":
            return ['SMS', 'WHATSAPP', 'RADIO', 'WEB', 'MOBILE_APP']
        elif alert_level == "ORANGE":
            return ['SMS', 'WHATSAPP', 'WEB', 'MOBILE_APP']
        elif alert_level == "JAUNE":
            return ['SMS', 'WEB', 'MOBILE_APP']
        else:  # VERT
            return ['WEB', 'MOBILE_APP']
