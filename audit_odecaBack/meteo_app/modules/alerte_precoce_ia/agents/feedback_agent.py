"""
Feedback Agent - Alert delivery feedback analysis
"""
from typing import List
from alerte_precoce_ia.models import FeedbackEvent


class FeedbackAgent:
    """
    Agent for analyzing feedback on alert dissemination.
    
    - Receives feedback events (delivery status, field reports)
    - Calculates effectiveness metrics
    - Identifies main issues
    """
    
    @staticmethod
    def summarize_feedback(events: List[FeedbackEvent]) -> dict:
        """
        Calculate feedback summary from events.
        
        Args:
            events: List of FeedbackEvent instances
        
        Returns:
            Dictionary with total_events, success_rate, and issues
        """
        if not events:
            return {
                'total_events': 0,
                'success_rate': 0.0,
                'issues': []
            }
        
        total = len(events)
        successes = sum(1 for e in events if e.success)
        success_rate = successes / total
        
        # Collect failure descriptions as issues (limit to 10)
        issues = [e.description for e in events if not e.success][:10]
        
        return {
            'total_events': total,
            'success_rate': success_rate,
            'issues': issues,
        }
