"""
Expert Validation System - Human-in-the-loop validation
"""
from typing import List, Optional
from datetime import timedelta
from django.utils import timezone
from django.db import transaction
from alerte_precoce_ia.models import (
    AlertDecision, RiskAssessment
)


class ExpertValidatorSystem:
    """
    System for expert validation of AI-generated alerts.
    Implements human-in-the-loop workflow.
    """
    
    def __init__(self, expert: Optional[ExpertProfile] = None):
        self.expert = expert
    
    def create_validation_request(
        self,
        decision: AlertDecision,
        expert: Optional[ExpertProfile] = None,
        deadline_minutes: int = 30
    ) -> ValidationRequest:
        """
        Create a validation request for expert review.
        
        Args:
            decision: AlertDecision to validate
            expert: Expert to assign (uses default if not provided)
            deadline_minutes: Minutes until deadline
        
        Returns:
            ValidationRequest instance (saved to DB)
        """
        if expert is None:
            expert = self.expert
        
        if expert is None:
            raise ValueError("No expert provided and no default expert set")
        
        # Generate request ID
        zone_id = decision.assessment.zone_data.zone.zone_id
        timestamp = timezone.now().strftime("%Y%m%d_%H%M%S")
        request_id = f"VAL_{zone_id}_{timestamp}"
        
        # Determine priority based on risk level
        risk_level = decision.assessment.level
        priority_map = {
            'FAIBLE': 'LOW',
            'MODERE': 'MEDIUM',
            'ELEVE': 'HIGH',
            'CRITIQUE': 'CRITICAL',
        }
        priority = priority_map.get(risk_level, 'MEDIUM')
        
        # Create validation request
        deadline = timezone.now() + timedelta(minutes=deadline_minutes)
        
        validation_request = ValidationRequest.objects.create(
            request_id=request_id,
            decision=decision,
            expert=expert,
            deadline=deadline,
            priority=priority,
            status='PENDING',
        )
        
        return validation_request
    
    @transaction.atomic
    def submit_validation(
        self,
        validation_request: ValidationRequest,
        decision: str,
        technical_justification: str,
        confidence_level: float,
        modified_alert_level: Optional[str] = None,
        data_sources_verified: Optional[List[str]] = None,
        recommended_actions: Optional[List[str]] = None,
    ) -> ExpertValidation:
        """
        Submit expert validation decision.
        
        Args:
            validation_request: ValidationRequest to validate
            decision: 'APPROVED', 'REJECTED', or 'MODIFIED'
            technical_justification: Expert's justification
            confidence_level: Expert's confidence (0-1)
            modified_alert_level: Modified alert level if decision is 'MODIFIED'
            data_sources_verified: List of verified data sources
            recommended_actions: List of recommended actions
        
        Returns:
            ExpertValidation instance (saved to DB)
        """
        if validation_request.status != 'PENDING':
            raise ValueError(f"Validation request {validation_request.request_id} is not pending")
        
        # Create validation
        validation = ExpertValidation.objects.create(
            validation_request=validation_request,
            expert=validation_request.expert,
            decision=decision,
            technical_justification=technical_justification,
            confidence_level=confidence_level,
            modified_alert_level=modified_alert_level,
            data_sources_verified=data_sources_verified or [],
            recommended_actions=recommended_actions or [],
        )
        
        # Update validation request status
        validation_request.status = 'VALIDATED' if decision in ['APPROVED', 'MODIFIED'] else 'REJECTED'
        validation_request.save()
        
        return validation
    
    @staticmethod
    def get_pending_validations(expert: Optional[ExpertProfile] = None) -> List[ValidationRequest]:
        """Get all pending validation requests, optionally filtered by expert"""
        queryset = ValidationRequest.objects.filter(status='PENDING').select_related(
            'decision__assessment__zone_data__zone'
        )
        
        if expert:
            queryset = queryset.filter(expert=expert)
        
        return list(queryset)
    
    @staticmethod
    def get_validation_statistics(expert: Optional[ExpertProfile] = None) -> dict:
        """Get validation statistics for an expert"""
        queryset = ExpertValidation.objects.all()
        
        if expert:
            queryset = queryset.filter(expert=expert)
        
        total = queryset.count()
        if total == 0:
            return {
                'total_validations': 0,
                'approval_rate': 0.0,
                'rejection_rate': 0.0,
                'modification_rate': 0.0,
                'avg_confidence': 0.0,
            }
        
        approved = queryset.filter(decision='APPROVED').count()
        rejected = queryset.filter(decision='REJECTED').count()
        modified = queryset.filter(decision='MODIFIED').count()
        
        from django.db.models import Avg
        avg_confidence = queryset.aggregate(Avg('confidence_level'))['confidence_level__avg'] or 0.0
        
        return {
            'total_validations': total,
            'approval_rate': approved / total,
            'rejection_rate': rejected / total,
            'modification_rate': modified / total,
            'avg_confidence': avg_confidence,
        }
