"""
Tests pour l'endpoint /api/starlink/usage
"""
from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from unittest.mock import patch, Mock


class StarlinkUsageAPITestCase(TestCase):
    """Tests pour l'API Starlink Usage"""
    
    def setUp(self):
        self.client = APIClient()
        self.url = reverse('starlink-usage')
        self.valid_params = {
            'acc': 'ACC-5232391-32644-9',
            'sl': 'SL-DF-6891068-89947-83'
        }
    
    def test_missing_parameters(self):
        """Test avec paramètres manquants"""
        # Test sans paramètres
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertFalse(response.data['success'])
        
        # Test avec seulement acc
        response = self.client.get(self.url, {'acc': 'ACC-5232391-32644-9'})
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertFalse(response.data['success'])
        
        # Test avec seulement sl
        response = self.client.get(self.url, {'sl': 'SL-DF-6891068-89947-83'})
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertFalse(response.data['success'])
    
    def test_invalid_account_format(self):
        """Test avec format de compte invalide"""
        invalid_params = {
            'acc': 'INVALID-FORMAT',
            'sl': 'SL-DF-6891068-89947-83'
        }
        response = self.client.get(self.url, invalid_params)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertFalse(response.data['success'])
    
    def test_invalid_asset_format(self):
        """Test avec format d'asset invalide"""
        invalid_params = {
            'acc': 'ACC-5232391-32644-9',
            'sl': 'INVALID-FORMAT'
        }
        response = self.client.get(self.url, invalid_params)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertFalse(response.data['success'])
    
    @patch('audit_odecaBack.starlink_app.services.starlink_billing_service.StarlinkBillingService.get_usage_data')
    def test_successful_request(self, mock_get_usage_data):
        """Test avec requête réussie"""
        # Mock des données de retour
        mock_data = {
            'billing_cycles': [
                {
                    'cycle_id': '123',
                    'start_date': '2024-01-01',
                    'end_date': '2024-01-31',
                    'usage': 100.5
                }
            ]
        }
        mock_get_usage_data.return_value = mock_data
        
        response = self.client.get(self.url, self.valid_params)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(response.data['success'])
        self.assertEqual(response.data['data']['account_number'], self.valid_params['acc'])
        self.assertEqual(response.data['data']['asset_number'], self.valid_params['sl'])
        self.assertEqual(response.data['data']['usage_data'], mock_data)
    
    @patch('audit_odecaBack.starlink_app.services.starlink_billing_service.StarlinkBillingService.get_usage_data')
    def test_api_error(self, mock_get_usage_data):
        """Test avec erreur de l'API Starlink"""
        mock_get_usage_data.return_value = None
        
        response = self.client.get(self.url, self.valid_params)
        self.assertEqual(response.status_code, status.HTTP_500_INTERNAL_SERVER_ERROR)
        self.assertFalse(response.data['success'])
        self.assertIn('error', response.data)
    
    def test_url_pattern(self):
        """Test que l'URL est correctement configurée"""
        from django.urls import resolve
        resolver = resolve('/api/starlink/usage/')
        self.assertEqual(resolver.view_name, 'starlink-usage')