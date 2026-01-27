from django.test import TestCase
from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from .models import StarlinkTypeClient
from .modules.starlink_client_kit_abonnement.models import StarlinkClientKitAbonnement
from .modules.starlink_type_kit.models import StarlinkTypeKit
from .modules.starlink_type_abonnement.models import StarlinkTypeAbonnement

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

class StarlinkClientKitAbonnementModelTest(TestCase):
    def setUp(self):
        self.type_kit = StarlinkTypeKit.objects.create(nom="Kit Standard")
        self.type_abonnement = StarlinkTypeAbonnement.objects.create(description="Abonnement Mensuel")
    
    def test_string_representation_with_code_and_site(self):
        client_kit = StarlinkClientKitAbonnement(
            code_client="CLI001",
            site="Site A"
        )
        self.assertEqual(str(client_kit), "CLI001 - Site A")
    
    def test_string_representation_without_code_and_site(self):
        client_kit = StarlinkClientKitAbonnement(id=1)
        self.assertEqual(str(client_kit), "Client Kit 1")
    
    def test_foreign_key_relationships(self):
        client_kit = StarlinkClientKitAbonnement.objects.create(
            code_client="CLI002",
            service_line="SL001",
            site="Site B",
            type_kit=self.type_kit,
            type_abonnement=self.type_abonnement
        )
        self.assertEqual(client_kit.type_kit, self.type_kit)
        self.assertEqual(client_kit.type_abonnement, self.type_abonnement)

class StarlinkClientKitAbonnementAPITest(APITestCase):
    def setUp(self):
        self.type_kit = StarlinkTypeKit.objects.create(nom="Kit Standard")
        self.type_abonnement = StarlinkTypeAbonnement.objects.create(description="Abonnement Mensuel")
        self.client_kit = StarlinkClientKitAbonnement.objects.create(
            code_client="CLI001",
            service_line="SL001",
            site="Site Test",
            type_kit=self.type_kit,
            type_abonnement=self.type_abonnement
        )
    
    def test_get_client_kit_abonnement_list(self):
        url = reverse('starlinkclientkitabonnement-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_get_client_kit_abonnement_detail(self):
        url = reverse('starlinkclientkitabonnement-detail', kwargs={'pk': self.client_kit.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['code_client'], 'CLI001')
    
    def test_create_client_kit_abonnement(self):
        url = reverse('starlinkclientkitabonnement-list')
        data = {
            'code_client': 'CLI002',
            'service_line': 'SL002',
            'site': 'Site Test 2',
            'type_kit': self.type_kit.id,
            'type_abonnement': self.type_abonnement.id
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(StarlinkClientKitAbonnement.objects.count(), 2)
    
    def test_update_client_kit_abonnement(self):
        url = reverse('starlinkclientkitabonnement-detail', kwargs={'pk': self.client_kit.pk})
        data = {
            'code_client': 'CLI001_UPDATED',
            'service_line': 'SL001_UPDATED',
            'site': 'Site Test Updated',
            'type_kit': self.type_kit.id,
            'type_abonnement': self.type_abonnement.id
        }
        response = self.client.put(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.client_kit.refresh_from_db()
        self.assertEqual(self.client_kit.code_client, 'CLI001_UPDATED')
    
    def test_delete_client_kit_abonnement(self):
        url = reverse('starlinkclientkitabonnement-detail', kwargs={'pk': self.client_kit.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(StarlinkClientKitAbonnement.objects.count(), 0)