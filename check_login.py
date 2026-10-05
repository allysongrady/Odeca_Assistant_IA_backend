import django, os, sys
sys.path.insert(0, r'd:\Projets\Mediabox\audit_odeca_backend\audit_odecaBack')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'audit_odecaBack.settings')
django.setup()

from gestionUtilisateur.modules.admin_user.serialisers import CustomTokenObtainPairSerializer

s = CustomTokenObtainPairSerializer()
print('Champs du serializer:', list(s.fields.keys()))
print('username_field:', s.username_field)
