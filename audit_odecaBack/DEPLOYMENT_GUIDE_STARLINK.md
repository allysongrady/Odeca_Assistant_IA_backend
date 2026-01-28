# 🚀 Guide de déploiement - API Starlink Usage

## 🔍 Diagnostic des erreurs en production

Si vous obtenez une "Internal Server Error" en production, suivez ces étapes :

### 1. Vérification immédiate

Accédez à l'endpoint de diagnostic :
```
https://apps.mediabox.bi:8030/starlink/health/
```

Cet endpoint vous donnera des informations détaillées sur l'état du système.

### 2. Commandes de diagnostic

Connectez-vous au serveur et exécutez :

```bash
# Diagnostic complet
python manage.py diagnose_starlink

# Vérification du déploiement
python manage.py deploy_check_starlink

# Avec correction automatique
python manage.py deploy_check_starlink --fix
```

### 3. Problèmes courants et solutions

#### A. Configuration manquante

**Symptôme :** Configuration Starlink incomplète

**Solution :**
```python
# Dans settings.py, vérifiez que ces variables sont définies :
STARLINK_AUTH_URL = "https://www.starlink.com/api/auth/connect/token"
STARLINK_API_BASE = "https://web-api.starlink.com/enterprise/v1/account"
STARLINK_CLIENT_ID = "6433c84f-00db-4760-8ba3-f03c8513e738"
STARLINK_CLIENT_SECRET = "aZ9Tq7BvX3LpN6mRcY0k"
```

#### B. Dépendances manquantes

**Symptôme :** ImportError ou ModuleNotFoundError

**Solution :**
```bash
# Installer les dépendances
pip install -r requirements_starlink.txt

# Ou individuellement
pip install requests>=2.28.0
pip install django-redis>=5.2.0
```

#### C. Permissions de fichiers

**Symptôme :** Erreur d'écriture dans les logs

**Solution :**
```bash
# Créer le dossier logs
mkdir -p logs

# Donner les permissions d'écriture
chmod 755 logs
chown www-data:www-data logs  # Ajustez selon votre serveur web
```

#### D. Cache non configuré

**Symptôme :** Erreur de cache

**Solution :**
```python
# Dans settings.py, configurez le cache
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.locmem.LocMemCache',
        'LOCATION': 'unique-snowflake',
    }
}
```

#### E. Problème de réseau/SSL

**Symptôme :** Erreur de connexion à l'API Starlink

**Solution :**
```bash
# Tester la connectivité
curl -I https://www.starlink.com/api/auth/connect/token

# Vérifier les certificats SSL
python -c "import ssl; print(ssl.get_default_verify_paths())"
```

### 4. Logs de débogage

#### Activer les logs détaillés

```python
# Dans settings.py
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'file': {
            'level': 'DEBUG',
            'class': 'logging.FileHandler',
            'filename': '/path/to/logs/starlink_debug.log',
        },
        'console': {
            'level': 'DEBUG',
            'class': 'logging.StreamHandler',
        },
    },
    'loggers': {
        'starlink_app': {
            'handlers': ['file', 'console'],
            'level': 'DEBUG',
            'propagate': True,
        },
    },
}
```

#### Consulter les logs

```bash
# Logs Django
tail -f /path/to/logs/starlink.log

# Logs du serveur web (Nginx/Apache)
tail -f /var/log/nginx/error.log
tail -f /var/log/apache2/error.log

# Logs système
journalctl -u your-django-service -f
```

### 5. Test des endpoints

#### Test manuel

```bash
# Test de santé
curl https://apps.mediabox.bi:8030/starlink/health/

# Test de l'endpoint usage (doit retourner erreur 400)
curl https://apps.mediabox.bi:8030/starlink/usage/

# Test avec paramètres
curl "https://apps.mediabox.bi:8030/starlink/usage/?acc=ACC-5232391-32644-9&sl=SL-DF-6891068-89947-83"
```

#### Test avec authentification

Si votre serveur nécessite une authentification :

```bash
# Avec token JWT
curl -H "Authorization: Bearer YOUR_TOKEN" https://apps.mediabox.bi:8030/starlink/usage/

# Avec authentification basique
curl -u username:password https://apps.mediabox.bi:8030/starlink/usage/
```

### 6. Configuration serveur web

#### Nginx

```nginx
location /starlink/ {
    proxy_pass http://127.0.0.1:8000;
    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto $scheme;
    
    # Timeout pour les appels API longs
    proxy_read_timeout 60s;
    proxy_connect_timeout 60s;
}
```

#### Apache

```apache
<Location "/starlink/">
    ProxyPass "http://127.0.0.1:8000/"
    ProxyPassReverse "http://127.0.0.1:8000/"
    ProxyPreserveHost On
    
    # Timeout pour les appels API longs
    ProxyTimeout 60
</Location>
```

### 7. Variables d'environnement

Créez un fichier `.env` pour la production :

```bash
# .env
DJANGO_DEBUG=False
DJANGO_SECRET_KEY=your-secret-key
STARLINK_CLIENT_ID=6433c84f-00db-4760-8ba3-f03c8513e738
STARLINK_CLIENT_SECRET=aZ9Tq7BvX3LpN6mRcY0k
DATABASE_URL=postgresql://user:pass@localhost/dbname
REDIS_URL=redis://localhost:6379/0
```

### 8. Checklist de déploiement

- [ ] Configuration Starlink complète
- [ ] Dépendances installées
- [ ] Dossier logs créé avec permissions
- [ ] Cache configuré
- [ ] Variables d'environnement définies
- [ ] DEBUG=False en production
- [ ] ALLOWED_HOSTS configuré
- [ ] Serveur web configuré
- [ ] SSL/TLS activé
- [ ] Tests des endpoints passés

### 9. Monitoring

#### Surveillance des endpoints

```bash
# Script de monitoring simple
#!/bin/bash
while true; do
    status=$(curl -s -o /dev/null -w "%{http_code}" https://apps.mediabox.bi:8030/starlink/health/)
    if [ $status -ne 200 ]; then
        echo "$(date): Endpoint health down - Status: $status"
    fi
    sleep 60
done
```

#### Alertes

Configurez des alertes pour :
- Erreurs 500 répétées
- Temps de réponse élevé
- Échecs d'authentification Starlink
- Espace disque faible (logs)

### 10. Support

En cas de problème persistant :

1. Collectez les logs complets
2. Exécutez `python manage.py diagnose_starlink`
3. Testez l'endpoint de santé
4. Vérifiez la connectivité réseau
5. Contactez l'équipe de support avec ces informations

## 🎯 URLs de test

- **Santé :** `https://apps.mediabox.bi:8030/starlink/health/`
- **Usage :** `https://apps.mediabox.bi:8030/starlink/usage/?acc=ACC-5232391-32644-9&sl=SL-DF-6891068-89947-83`
- **Documentation :** `https://apps.mediabox.bi:8030/api/docs/`