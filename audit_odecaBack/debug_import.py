import os
import django
import sys

# Setup Django environment
sys.path.append(r'd:\Projets\Mediabox\audit_odeca_backend\audit_odecaBack')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'audit_odecaBack.settings')
django.setup()

try:
    from starlink_app.modules.starlink_client_kit_abonnement.models import StarlinkClientKitAbonnement
    print("Model imported successfully")
except Exception as e:
    print(f"Error importing model: {e}")

try:
    from starlink_app.urls import router
    print("Starlink router imported successfully")
    print("Registered urls:")
    for url in router.urls:
        print(url)
except Exception as e:
    print(f"Error importing starlink router: {e}")
