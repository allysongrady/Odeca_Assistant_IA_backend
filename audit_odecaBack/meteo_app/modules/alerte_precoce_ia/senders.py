"""
Alert Senders - Actual implementation for sending alerts
Implements SMS, WhatsApp, Web (WebSocket), and Mobile App (Push) channels
"""
import logging
import requests
from typing import List, Dict, Any, Optional
from django.utils import timezone
from django.conf import settings

logger = logging.getLogger(__name__)


class BaseSender:
    """Base class for alert senders"""
    
    def __init__(self):
        self.enabled = True
    
    def send(self, phone: str, message: str) -> Dict[str, Any]:
        """
        Send alert to a phone number
        
        Args:
            phone: Phone number
            message: Alert message
        
        Returns:
            Dict with success status and details
        """
        raise NotImplementedError
    
    def is_enabled(self) -> bool:
        return self.enabled


class SMSSender(BaseSender):
    """
    SMS sender implementation
    Configure your SMS gateway in settings.py
    """
    
    def __init__(self):
        self.enabled = getattr(settings, 'SMS_ENABLED', False)
        self.gateway_url = getattr(settings, 'SMS_GATEWAY_URL', None)
        self.api_key = getattr(settings, 'SMS_API_KEY', None)
        self.sender_id = getattr(settings, 'SMS_SENDER_ID', 'ALERT-BDI')
    
    def send(self, phone: str, message: str) -> Dict[str, Any]:
        """Send SMS via configured gateway"""
        if not self.is_enabled():
            logger.warning("SMS sending is disabled")
            return {'success': False, 'error': 'SMS disabled'}
        
        if not self.gateway_url:
            logger.error("SMS gateway URL not configured")
            return {'success': False, 'error': 'Gateway not configured'}
        
        try:
            # Example SMS gateway API call
            # Adapt this to your specific SMS gateway
            payload = {
                'api_key': self.api_key,
                'sender': self.sender_id,
                'to': phone,
                'message': message,
            }
            
            response = requests.post(
                self.gateway_url,
                json=payload,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                return {
                    'success': True,
                    'message_id': result.get('message_id'),
                    'response': result
                }
            else:
                return {
                    'success': False,
                    'error': f"HTTP {response.status_code}: {response.text}"
                }
        
        except Exception as e:
            logger.error(f"SMS sending error: {e}")
            return {'success': False, 'error': str(e)}


class WhatsAppSender(BaseSender):
    """
    WhatsApp sender implementation
    Uses WhatsApp Business API
    """
    
    def __init__(self):
        self.enabled = getattr(settings, 'WHATSAPP_ENABLED', False)
        self.api_url = getattr(settings, 'WHATSAPP_API_URL', None)
        self.api_token = getattr(settings, 'WHATSAPP_API_TOKEN', None)
        self.phone_number_id = getattr(settings, 'WHATSAPP_PHONE_ID', None)
    
    def send(self, phone: str, message: str) -> Dict[str, Any]:
        """Send WhatsApp message via Business API"""
        if not self.is_enabled():
            logger.warning("WhatsApp sending is disabled")
            return {'success': False, 'error': 'WhatsApp disabled'}
        
        if not self.api_url or not self.api_token:
            logger.error("WhatsApp API not configured")
            return {'success': False, 'error': 'API not configured'}
        
        try:
            # Format phone number (remove + and add country code if needed)
            formatted_phone = phone.replace('+', '').replace(' ', '')
            if not formatted_phone.startswith('257'):
                formatted_phone = '257' + formatted_phone
            
            url = f"{self.api_url}/{self.phone_number_id}/messages"
            
            headers = {
                'Authorization': f'Bearer {self.api_token}',
                'Content-Type': 'application/json',
            }
            
            payload = {
                'messaging_product': 'whatsapp',
                'to': formatted_phone,
                'type': 'text',
                'text': {
                    'body': message
                }
            }
            
            response = requests.post(url, json=payload, headers=headers, timeout=30)
            
            if response.status_code == 200:
                result = response.json()
                return {
                    'success': True,
                    'message_id': result.get('messages', [{}])[0].get('id'),
                    'response': result
                }
            else:
                return {
                    'success': False,
                    'error': f"HTTP {response.status_code}: {response.text}"
                }
        
        except Exception as e:
            logger.error(f"WhatsApp sending error: {e}")
            return {'success': False, 'error': str(e)}


class PushSender(BaseSender):
    """
    Push notification sender for mobile app
    Uses Firebase Cloud Messaging (FCM)
    """
    
    def __init__(self):
        self.enabled = getattr(settings, 'PUSH_ENABLED', False)
        self.fcm_api_key = getattr(settings, 'FCM_API_KEY', None)
    
    def send(self, device_token: str, title: str, message: str, data: Dict = None) -> Dict[str, Any]:
        """Send push notification via FCM"""
        if not self.is_enabled():
            logger.warning("Push notifications are disabled")
            return {'success': False, 'error': 'Push disabled'}
        
        if not self.fcm_api_key:
            logger.error("FCM API key not configured")
            return {'success': False, 'error': 'FCM not configured'}
        
        try:
            headers = {
                'Authorization': f'key={self.fcm_api_key}',
                'Content-Type': 'application/json',
            }
            
            payload = {
                'to': device_token,
                'notification': {
                    'title': title,
                    'body': message,
                },
                'data': data or {},
            }
            
            response = requests.post(
                'https://fcm.googleapis.com/fcm/send',
                json=payload,
                headers=headers,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                return {
                    'success': result.get('success', 0) > 0,
                    'message_id': result.get('results', [{}])[0].get('message_id'),
                    'response': result
                }
            else:
                return {
                    'success': False,
                    'error': f"HTTP {response.status_code}: {response.text}"
                }
        
        except Exception as e:
            logger.error(f"Push notification error: {e}")
            return {'success': False, 'error': str(e)}


class WebSender(BaseSender):
    """
    Web sender for real-time alerts
    Uses Django Channels for WebSocket
    """
    
    def __init__(self):
        self.enabled = getattr(settings, 'WEBSOCKET_ENABLED', False)
    
    def broadcast(self, channel: str, message: Dict[str, Any]) -> Dict[str, Any]:
        """Broadcast message to WebSocket channel"""
        if not self.is_enabled():
            logger.warning("WebSocket is disabled")
            return {'success': False, 'error': 'WebSocket disabled'}
        
        try:
            from channels.layers import get_channel_layer
            from asgiref.sync import async_to_sync
            
            channel_layer = get_channel_layer()
            
            async_to_sync(channel_layer.group_send)(
                channel,
                {
                    'type': 'alert.message',
                    'message': message
                }
            )
            
            return {'success': True}
        
        except Exception as e:
            logger.error(f"WebSocket broadcast error: {e}")
            return {'success': False, 'error': str(e)}


class AlertSenderService:
    """
    Main service for sending alerts through all channels
    """
    
    def __init__(self):
        self.sms_sender = SMSSender()
        self.whatsapp_sender = WhatsAppSender()
        self.push_sender = PushSender()
        self.web_sender = WebSender()
    
    def send_alert(self, diffusion, recipients: List[Dict[str, str]] = None) -> Dict[str, Any]:
        """
        Send alert through the appropriate channel
        
        Args:
            diffusion: AlertDiffusion instance
            recipients: List of recipient dicts with 'phone', 'device_token', etc.
        
        Returns:
            Dict with sending results
        """
        channel = diffusion.channel
        message = diffusion.decision.message_fr
        zone_id = diffusion.decision.assessment.zone_id
        alert_level = diffusion.decision.alert_level
        
        results = []
        
        if channel == 'SMS':
            for recipient in (recipients or []):
                phone = recipient.get('phone')
                if phone:
                    result = self.sms_sender.send(phone, message)
                    results.append({'phone': phone, **result})
        
        elif channel == 'WHATSAPP':
            for recipient in (recipients or []):
                phone = recipient.get('phone')
                if phone:
                    result = self.whatsapp_sender.send(phone, message)
                    results.append({'phone': phone, **result})
        
        elif channel == 'MOBILE_APP':
            for recipient in (recipients or []):
                device_token = recipient.get('device_token')
                if device_token:
                    result = self.push_sender.send(
                        device_token,
                        f"ALERTE {alert_level} - {zone_id}",
                        message,
                        {'zone_id': zone_id, 'alert_level': alert_level}
                    )
                    results.append({'device_token': device_token, **result})
        
        elif channel == 'WEB':
            result = self.web_sender.broadcast('alerts', {
                'zone_id': zone_id,
                'alert_level': alert_level,
                'message': message,
                'timestamp': timezone.now().isoformat()
            })
            results.append(result)
        
        elif channel == 'RADIO':
            # Radio requires manual intervention
            results.append({
                'success': True,
                'note': 'Radio alerts require manual broadcast'
            })
        
        # Update diffusion status
        all_success = all(r.get('success', False) for r in results) if results else False
        
        if all_success:
            diffusion.sent = True
            diffusion.sent_at = timezone.now()
        else:
            errors = [r.get('error', '') for r in results if not r.get('success', False)]
            diffusion.error_message = '; '.join(errors)
        
        diffusion.save()
        
        return {
            'diffusion_id': diffusion.id,
            'channel': channel,
            'success': all_success,
            'results': results
        }
    
    def send_pending_diffusions(self, limit: int = 100) -> Dict[str, Any]:
        """
        Send all pending diffusions
        
        Args:
            limit: Maximum number of diffusions to process
        
        Returns:
            Summary of sending results
        """
        from .model import AlertDiffusion
        
        pending = AlertDiffusion.objects.filter(
            sent=False
        ).select_related(
            'decision__assessment'
        ).order_by('created_at')[:limit]
        
        results = {
            'total': 0,
            'sent': 0,
            'failed': 0,
            'details': []
        }
        
        for diffusion in pending:
            # Get recipients for this zone
            recipients = self._get_recipients_for_zone(
                diffusion.decision.assessment.zone_id,
                diffusion.channel
            )
            
            result = self.send_alert(diffusion, recipients)
            results['total'] += 1
            
            if result['success']:
                results['sent'] += 1
            else:
                results['failed'] += 1
            
            results['details'].append(result)
        
        return results
    
    def _get_recipients_for_zone(self, zone_id: str, channel: str) -> List[Dict[str, str]]:
        """
        Get recipients for a zone and channel
        Override this method to integrate with your user/contact database
        
        Args:
            zone_id: Zone identifier
            channel: Channel type (SMS, WHATSAPP, etc.)
        
        Returns:
            List of recipient dicts
        """
        # TODO: Implement based on your contact database
        # Example: return [{'phone': '+25771234567'}, ...]
        return []