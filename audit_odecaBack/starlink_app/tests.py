from django.test import TestCase
from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from .models import StarlinkTypeClient

class StarlinkTypeClientModelTest(TestCase):
    def test_string_representation(self):
        type_client = StarlinkTypeClient(description="Client Particulier")
        self.assertEqual(str(type_client), "Client Particulier")
    
    def test_string_representation_without_description(self):
        type_client = StarlinkTypeClient(id=1)
        self.assertEqual(str(type_client), "Type Client 1")

class StarlinkTypeClientAPITest(APITestCase):
    def setUp(self):
        self.type_client = StarlinkTypeClient.objects.create(
            description="Client Entreprise"
        )
    
    def test_get_type_client_list(self):
        url = reverse('starlinktypeclient-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_get_type_client_detail(self):