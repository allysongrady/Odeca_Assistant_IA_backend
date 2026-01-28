# 🚨 Résolution d'urgence - Erreur production Starlink

## 🎯 Actions immédiates à effectuer

### 1. Tests de diagnostic par ordre de priorité

Testez ces URLs dans l'ordre pour identifier où ça bloque :

```bash
# Test 1: Ultra-minimal (ne peut pas échouer)
curl https://apps.mediabox.bi:8030/starlink/test/

# Test 2: Minimal avec diagnostic
curl https://apps.mediabox.bi:8030/starlink/minimal/

# Test 3: Debug complet
curl https://apps.mediabox.bi:8030/starlink/debug/
```

### 2. Scripts de diagnostic sur le serveur

Connectez-vous au serveur et exécutez :

```bash
# Diagnostic complet
python production_debug.py

# Vérification des différences
python check_production_differences.py
```

### 3. Causes probables et solutions

#### A. Package `requests` manquant
```bash
# Solution
pip install requests
# ou
pip install -r requirements_starlink.txt
```

#### B. Configuration Django incomplète
```python
# Vérifiez dans settings.py que ces variables existent :
STARLINK_AUTH_URL = "https://www.starlink.com/api/auth/connect/token"
STARLINK_API_BASE = "https://web-api.starlink.com/enterprise/v1/account"
STARLINK_CLIENT_ID = "6433c84f-00db-4760-8ba3-f03c8513e738"
STARLINK_CLIENT_SECRET = "aZ9Tq7BvX3LpN6mRcY0k"
```

#### C. Problème d'import au niveau module
```python
# Dans starlink_app/urls.py, commentez temporairement les imports problématiques :
# from .views.starlink_usage_view import StarlinkUsageAPIView
# from .views.health_check_view import StarlinkHealthCheckView

# Gardez seulement :
from .views.minimal_debug import minimal_debug_view, ultra_minimal_view
```

#### D. Permissions de fichiers
```bash
# Créer le dossier logs
mkdir -p logs
chmod 755 logs

# Si vous utilisez un serveur web (nginx/apache)
chown www-data:www-data logs
```

#### E. Cache Django non configuré
```python
# Ajoutez dans settings.py :
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.locmem.LocMemCache',
        'LOCATION': 'unique-snowflake',
    }
}
```

### 4. Solution de contournement immédiate

Si le problème persiste, utilisez cette version minimale qui fonctionne :

```python
# Dans starlink_app/urls.py, remplacez tout par :
from django.urls import path
from .views.minimal_debug import ultra_minimal_view, minimal_debug_view

urlpatterns = [
    path('test/', ultra_minimal_view, name='starlink-test'),
    path('minimal/', minimal_debug_view, name='starlink-minimal'),
]
```

### 5. Vérification des logs

```bash
# Logs Django
tail -f logs/starlink.log

# Logs serveur web
tail -f /var/log/nginx/error.log
# ou
tail -f /var/log/apache2/error.log

# Logs système
journalctl -u your-django-service -f
```

### 6. Test de l'endpoint fonctionnel

Une fois que `/starlink/test/` fonctionne, ajoutez progressivement :

1. ✅ `/starlink/test/` - Ultra-minimal
2. ✅ `/starlink/minimal/` - Avec diagnostic
3. ✅ `/starlink/usage-safe/` - Version sécurisée
4. ✅ `/starlink/usage/` - Version complète

### 7. Redémarrage des services

```bash
# Redémarrer Django (selon votre configuration)
sudo systemctl restart your-django-service

# Redémarrer le serveur web
sudo systemctl restart nginx
# ou
sudo systemctl restart apache2

# Recharger la configuration
sudo systemctl reload nginx
```

### 8. Variables d'environnement

Vérifiez que ces variables sont définies :

```bash
export DJANGO_SETTINGS_MODULE=audit_odecaBack.settings
export PYTHONPATH=/path/to/your/project
```

### 9. Collecte des informations pour debug

Si le problème persiste, collectez ces informations :

```bash
# Version Python
python --version

# Packages installés
pip list | grep -E "(django|requests|rest)"

# Structure des fichiers
ls -la starlink_app/
ls -la starlink_app/views/

# Test d'import
python -c "import requests; print('OK')"
python -c "import rest_framework; print('OK')"
```

### 10. Solution d'urgence - Endpoint minimal fonctionnel

Créez un fichier temporaire `starlink_app/emergency_urls.py` :

```python
from django.http import JsonResponse
from django.urls import path

def emergency_usage(request):
    acc = request.GET.get('acc')
    sl = request.GET.get('sl')
    
    if not acc or not sl:
        return JsonResponse({
            'success': False,
            'error': 'Paramètres manquants',
            'details': 'acc et sl requis'
        }, status=400)
    
    return JsonResponse({
        'success': True,
        'message': 'Endpoint d\'urgence - fonctionnel',
        'data': {
            'account_number': acc,
            'asset_number': sl,
            'status': 'emergency_mode'
        }
    })

urlpatterns = [
    path('usage/', emergency_usage, name='emergency-usage'),
]
```

Et modifiez `starlink_app/urls.py` :

```python
from django.urls import path, include
from . import emergency_urls

urlpatterns = [
    path('', include(emergency_urls)),
]
```

## 🎯 Ordre de priorité des actions

1. **Immédiat** : Tester `/starlink/test/`
2. **Urgent** : Exécuter `production_debug.py`
3. **Important** : Vérifier les packages Python
4. **Critique** : Consulter les logs d'erreur
5. **Final** : Implémenter la solution d'urgence si nécessaire

## 📞 Support

Si aucune solution ne fonctionne, contactez avec :
- Résultats des tests de diagnostic
- Logs d'erreur complets
- Version Python et packages installés
- Configuration du serveur web