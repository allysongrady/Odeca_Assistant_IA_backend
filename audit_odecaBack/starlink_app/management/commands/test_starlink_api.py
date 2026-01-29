"""
Commande Django pour tester l'API Starlink
"""
from django.core.management.base import BaseCommand
from starlink_app.services.starlink_auth_service import StarlinkAuthService
from starlink_app.services.starlink_billing_service import StarlinkBillingService


class Command(BaseCommand):
    help = 'Test l\'API Starlink avec des données d\'exemple'
    
    def add_arguments(self, parser):
        parser.add_argument(
            '--acc',
            type=str,
            default='ACC-5232391-32644-9',
            help='Numéro de compte Starlink'
        )
        parser.add_argument(
            '--sl',
            type=str,
            default='SL-DF-6891068-89947-83',
            help='Numéro de ligne de service'
        )
        parser.add_argument(
            '--auth-only',
            action='store_true',
            help='Tester seulement l\'authentification'
        )
    
    def handle(self, *args, **options):
        account_number = options['acc']
        asset_number = options['sl']
        auth_only = options['auth_only']
        
        self.stdout.write(
            self.style.SUCCESS('🚀 Test de l\'API Starlink')
        )
        
        # Test d'authentification
        self.stdout.write('\n📡 Test d\'authentification...')
        token = StarlinkAuthService.get_access_token()
        
        if token:
            self.stdout.write(
                self.style.SUCCESS(f'✅ Token obtenu: {token[:20]}...')
            )
        else:
            self.stdout.write(
                self.style.ERROR('❌ Échec de l\'authentification')
            )
            return
        
        if auth_only:
            self.stdout.write(
                self.style.SUCCESS('\n🎉 Test d\'authentification terminé avec succès!')
            )
            return
        
        # Test de récupération des données
        self.stdout.write(f'\n📊 Test de récupération des données pour:')
        self.stdout.write(f'   Account: {account_number}')
        self.stdout.write(f'   Asset: {asset_number}')
        
        usage_data = StarlinkBillingService.get_usage_data(account_number, asset_number)
        
        if usage_data:
            self.stdout.write(
                self.style.SUCCESS('✅ Données récupérées avec succès!')
            )
            self.stdout.write(f'📋 Aperçu des données: {str(usage_data)[:200]}...')
        else:
            self.stdout.write(
                self.style.ERROR('❌ Échec de récupération des données')
            )
        
        self.stdout.write(
            self.style.SUCCESS('\n🎉 Test terminé!')
        )