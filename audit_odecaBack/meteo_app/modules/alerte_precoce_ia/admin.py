"""
Django Admin configuration for the alert system
"""
from django.contrib import admin 
from .models import (
     
    RiskAssessment, AlertDecision, AlertDiffusion,
    FeedbackEvent, SurveillanceStatus, AlertRecipient, SystemLog
)



@admin.register(RiskAssessment)
class RiskAssessmentAdmin(admin.ModelAdmin):
    list_display = ['zone_id', 'level', 'score', 'pluie_mm_24h', 'created_at']
    list_filter = ['level']
    readonly_fields = ['created_at']


@admin.register(AlertDecision)
class AlertDecisionAdmin(admin.ModelAdmin):
    list_display = ['assessment', 'alert_level', 'should_alert', 'created_at']
    list_filter = ['alert_level', 'should_alert']
    readonly_fields = ['created_at']


@admin.register(AlertDiffusion)
class AlertDiffusionAdmin(admin.ModelAdmin):
    list_display = ['decision', 'channel', 'sent', 'sent_at']
    list_filter = ['channel', 'sent']


@admin.register(FeedbackEvent)
class FeedbackEventAdmin(admin.ModelAdmin):
    list_display = ['zone_id', 'channel', 'success', 'created_at']
    list_filter = ['channel', 'success']


@admin.register(SurveillanceStatus)
class SurveillanceStatusAdmin(admin.ModelAdmin):
    list_display = ['is_running', 'last_check', 'total_checks', 'total_alerts']
    readonly_fields = ['last_check', 'last_success', 'total_checks', 'total_alerts']


@admin.register(AlertRecipient)
class AlertRecipientAdmin(admin.ModelAdmin):
    list_display = ['name', 'phone', 'email', 'is_active']
    list_filter = ['is_active']
    search_fields = ['name', 'phone', 'email']


@admin.register(SystemLog)
class SystemLogAdmin(admin.ModelAdmin):
    list_display = ['timestamp', 'level', 'module', 'message', 'zone_id']
    list_filter = ['level', 'module']
    search_fields = ['message', 'zone_id']
    readonly_fields = ['timestamp', 'level', 'module', 'message', 'details', 'zone_id']
    
    def has_add_permission(self, request):
        return False  # Logs are created programmatically
