from datetime import timedelta
from dotenv import load_dotenv
from pathlib import Path
import sys
import os

# Définir BASE_DIR d'abord
BASE_DIR = Path(__file__).resolve().parent.parent

# Charger les variables d'environnement
env_path = BASE_DIR.parent / '.env'
if env_path.exists():
    load_dotenv(env_path)
else:
    load_dotenv()

sys.dont_write_bytecode = True

# Appliquer le patch pour PostgreSQL 12
import audit_odecaBack.db_patch
SECRET_KEY = 'django-insecure-z&hw0b5hwiugf*ht192zspbce&ub39msshkspwhc'

DEBUG = True
CORS_ORIGIN_ALLOW_ALL = True

CORS_ALLOW_HEADERS = [
    'accept',
    'accept-encoding',
    'authorization',
    'content-type',
    'dnt',
    'origin',
    'user-agent',
    'x-csrftoken',
    'x-requested-with',
    'x-api-key',
]
# ************************* CONFIGURATION DE LA BASE DE DONNEES *********************************

DB_NAME = os.getenv("POSTGRES_NAME")
DB_USER = os.getenv("POSTGRES_USER")
DB_PASSWORD = os.getenv("POSTGRES_PASSWORD")
DB_HOST = os.getenv("POSTGRES_HOST")
DB_PORT = os.getenv("POSTGRES_PORT")



ALLOWED_HOSTS = ["*"]

# PARAMETRAGE DES ENVOIS D'EMAIL
EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
EMAIL_PORT = 587
EMAIL_HOST = os.getenv("EMAIL_HOST")
EMAIL_HOST_USER = os.getenv("EMAIL_HOST_USER")
EMAIL_HOST_PASSWORD = os.getenv("EMAIL_HOST_PASSWORD")
EMAIL_USE_TLS = True
# EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
# EMAIL_PORT = 587
# EMAIL_HOST = "vps.mediabox.bi"
# EMAIL_HOST_USER = "starlink@mediabox.bi"
# EMAIL_HOST_PASSWORD = "STARLINKMediabox@2025"
# EMAIL_USE_TLS = True



INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'gestionUtilisateur',
    'drf_spectacular',
    "django_extensions",
    "rest_framework",
    "rest_framework_simplejwt",
    "django_filters",
    "corsheaders",
    'localisation_app',
    'adrf',
    'syst_app',
    'cafe_app',
    'societe_app',
    'osint_app',
    'django.contrib.postgres',
    'vison_app',
    'starlink_app',
    'meteo_app',
    'nyakiriza_app',

]


AUTH_USER_MODEL = "gestionUtilisateur.admin_user"

MIDDLEWARE = [
    "corsheaders.middleware.CorsMiddleware",
    "audit_odecaBack.middleware.NormalizePathMiddleware",
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    'starlink_app.middleware.audit_middleware.AuditMiddleware',  # Middleware d'audit
]
SILENCED_SYSTEM_CHECKS = [
    "models.E028",
]

ROOT_URLCONF = 'audit_odecaBack.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'audit_odecaBack.wsgi.application'


# Database
# https://docs.djangoproject.com/en/5.2/ref/settings/#databases

# DATABASES = {
#     'default': {
#         'ENGINE': 'django.db.backends.sqlite3',
#         'NAME': BASE_DIR / 'db.sqlite3',
#     }
# }

# DATABASES = {
#     "default": {
#         "ENGINE": "django.db.backends.mysql",
#         "NAME": "odeca_conakry",
#         "USER": "root",
#         "PASSWORD": "",
#         "HOST": "localhost",
#         "PORT": 3306,
#     }
# }

# Database configuration - Using remote server
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': DB_NAME,
        'USER': DB_USER,
        'PASSWORD': DB_PASSWORD,
        'HOST': DB_HOST,
        'PORT': DB_PORT,
        'OPTIONS': {
            'options': '-c search_path=starlink,vision,meteo,nyakiriza,public',
            'connect_timeout': 10,  # Timeout de connexion
            'keepalives': 1,  # Activer les keepalives TCP
            'keepalives_idle': 30,  # Temps avant premier keepalive
            'keepalives_interval': 10,  # Intervalle entre keepalives
            'keepalives_count': 5,  # Nombre de tentatives
        },
        'CONN_MAX_AGE': 0,  # Désactiver le pooling pour tester
        'CONN_HEALTH_CHECKS': True,
    }
}


# DATABASES = {
#     "default": {
#         "ENGINE": "django.db.backends.postgresql",
#         "NAME": "biashara",
#         "USER": "neondb_owner",
#         "PASSWORD": "npg_gZ4eYlSdwr3o",
#         "HOST": "ep-tiny-sound-agslibpd-pooler.c-2.eu-central-1.aws.neon.tech",
#         "PORT": "5432",
#     }
# }


REST_FRAMEWORK = {
    # Pagination globale
    'DEFAULT_PAGINATION_CLASS': 'gestionUtilisateur.middleware.utils.GlobalPagination',
    'PAGE_SIZE': 5,

    # Filtres globaux
    'DEFAULT_FILTER_BACKENDS': [
        'django_filters.rest_framework.DjangoFilterBackend',
        'rest_framework.filters.SearchFilter',
        'rest_framework.filters.OrderingFilter',
    ],

    # Authentification et permissions
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        # 'rest_framework.permissions.IsAuthenticated',
        'rest_framework.permissions.AllowAny',
    ],

    # Schéma OpenAPI
    'DEFAULT_SCHEMA_CLASS': "drf_spectacular.openapi.AutoSchema",
}


SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(days=1),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=2),
    "ROTATE_REFRESH_TOKENS": False,
    "BLACKLIST_AFTER_ROTATION": False,
    "ALGORITHM": "HS256",
    "SIGNING_KEY": SECRET_KEY,
    "VERIFYING_KEY": None,
    "AUDIENCE": None,
    "ISSUER": None,
    "AUTH_HEADER_TYPES": ("Bearer",),
    "USER_ID_FIELD": "admin_id",
    "USER_ID_CLAIM": "admin_id",
    "AUTH_TOKEN_CLASSES": ("rest_framework_simplejwt.tokens.AccessToken",),
    "TOKEN_TYPE_CLAIM": "token_type",
    "JTI_CLAIM": "jti",
}

SPECTACULAR_SETTINGS = {
    "TITLE": "AUDIT ODECA API",
    "DESCRIPTION": """ Documentation de l'audit odeca """,
    "VERSION": "1.0.0",
    "COMPONENT_SPLIT_REQUEST": True,
    "SERVE_INCLUDE_SCHEMA": False,
    "SWAGGER_UI_SETTINGS": {
        "deepLinking": True,
        "persistAuthorization": True,
        "displayOperationId": True,
    },
    "PREPROCESSING_HOOKS": [],
    "POSTPROCESSING_HOOKS": [],
}


AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization
# https://docs.djangoproject.com/en/5.2/topics/i18n/

# LANGUAGE_CODE = 'en-us'

# TIME_ZONE = 'UTC'

# USE_I18N = True

# USE_TZ = True
auto_now_add=True
LANGUAGE_CODE = "fr-FR"
TIME_ZONE = 'Africa/Bujumbura'
USE_I18N = True
USE_TZ = False

# https://docs.djangoproject.com/en/5.2/howto/static-files/

STATIC_URL = 'static/'
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
# Default primary key field type
# https://docs.djangoproject.com/en/5.2/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# ************************* CONFIGURATION DU CACHE *********************************
# CACHES = {
#     'default': {
#         'BACKEND': 'django.core.cache.backends.locmem.LocMemCache',
#         'LOCATION': 'unique-snowflake',
#     }
# }
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.redis.RedisCache",
        "LOCATION": "redis://127.0.0.1:6379/1",
    }
}
# ************************* CONFIGURATION STARLINK API *********************************

# Configuration directe dans settings.py (plus fiable que .env en production)
STARLINK_AUTH_URL = "https://www.starlink.com/api/auth/connect/token"
STARLINK_API_BASE = "https://web-api.starlink.com/enterprise/v2/account"
STARLINK_CLIENT_ID = "6433c84f-00db-4760-8ba3-f03c8513e738"
STARLINK_CLIENT_SECRET = "aZ9Tq7BvX3LpN6mRcY0k"

# ************************* CONFIGURATION KOBO ODK *********************************
KOBO_API_TOKEN = os.getenv("KOBO_API_TOKEN", "")
KOBO_DOWNLOAD_TIMEOUT = 30  # secondes avant timeout lors du téléchargement des médias
KOBO_XFORM_ID_ODK = os.getenv("KOBO_XFORM_ID_ODK", "")

# ************************* CONFIGURATION AUDIT LOGGING *********************************
# Activer/désactiver l'audit logging
AUDIT_LOG_ENABLED = True

# Modèles à exclure de l'audit (en plus des modèles système)
AUDIT_LOG_EXCLUDE_MODELS = [
    'Session',
    'LogEntry',
    'ContentType',
    'Permission',
    'Group',
    # Ajoutez ici d'autres modèles à exclure si nécessaire
]

# Actions à exclure de l'audit (si nécessaire)
AUDIT_LOG_EXCLUDE_ACTIONS = []

