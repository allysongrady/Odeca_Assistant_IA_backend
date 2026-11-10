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

# CONFIGURATION DE L'API GROQ
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL", default="openai/gpt-oss-120b")

# CONFIGURATION DE LA BASE DE DONNEES CHROMA
CHROMA_DB_PATH = os.getenv("CHROMA_DB_PATH", default="./chroma_vanna_db")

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
    'starlink_assistant',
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
if DB_NAME:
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
else:
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': os.getenv("DB_NAME", BASE_DIR / 'db.sqlite3'),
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

# ************************* CONFIGURATION OBR EBMS *********************************
EBMS_API_BASE_URL = os.getenv("EBMS_API_BASE_URL", "https://ebms.obr.gov.bi:8443/ebms_api")
EBMS_USERNAME = os.getenv("EBMS_USERNAME")
EBMS_PASSWORD = os.getenv("EBMS_PASSWORD")
EBMS_TIMEOUT = int(os.getenv("EBMS_TIMEOUT", "30"))
EBMS_VERIFY_SSL = os.getenv("EBMS_VERIFY_SSL", "true").lower() in ("1", "true", "yes", "on")

EBMS_TAXPAYER_NAME = os.getenv("EBMS_TAXPAYER_NAME", "Mediabox Burundi")
EBMS_TAXPAYER_TIN = os.getenv("EBMS_TAXPAYER_TIN", "4000631509")
EBMS_SYSTEM_IDENTIFICATION = os.getenv("EBMS_SYSTEM_IDENTIFICATION", "ws400063150901368")
EBMS_TAXPAYER_TYPE = int(os.getenv("EBMS_TAXPAYER_TYPE", "2"))
EBMS_TAXPAYER_PROVINCE = os.getenv("EBMS_TAXPAYER_PROVINCE", "Bujumbura-mairie")
EBMS_TAXPAYER_COMMUNE = os.getenv("EBMS_TAXPAYER_COMMUNE", "Mukaza")
EBMS_TAXPAYER_AVENUE = os.getenv("EBMS_TAXPAYER_AVENUE", "Boulevard mwezi gisabo")
EBMS_TAXPAYER_QUARTIER = os.getenv("EBMS_TAXPAYER_QUARTIER", "Kiriri")
EBMS_TAXPAYER_RUE = os.getenv("EBMS_TAXPAYER_RUE", "")
EBMS_TAXPAYER_ADDRESS_NUMBER = os.getenv("EBMS_TAXPAYER_ADDRESS_NUMBER", "64")
EBMS_TAXPAYER_TRADE_NUMBER = os.getenv("EBMS_TAXPAYER_TRADE_NUMBER", "05887")
EBMS_TAXPAYER_POSTAL_NUMBER = os.getenv("EBMS_TAXPAYER_POSTAL_NUMBER", "6573")
EBMS_TAXPAYER_PHONE = os.getenv("EBMS_TAXPAYER_PHONE", "76 126 000")
EBMS_TAXPAYER_EMAIL = os.getenv("EBMS_TAXPAYER_EMAIL", "")
EBMS_VAT_TAXPAYER = int(os.getenv("EBMS_VAT_TAXPAYER", "1"))
EBMS_CT_TAXPAYER = int(os.getenv("EBMS_CT_TAXPAYER", "0"))
EBMS_TL_TAXPAYER = int(os.getenv("EBMS_TL_TAXPAYER", "0"))
EBMS_OTT_TAXPAYER = int(os.getenv("EBMS_OTT_TAXPAYER", "0"))
EBMS_TSCE_TAXPAYER = int(os.getenv("EBMS_TSCE_TAXPAYER", "0"))
EBMS_DEFAULT_CUSTOMER_VAT_PAYER = int(os.getenv("EBMS_DEFAULT_CUSTOMER_VAT_PAYER", "0"))
EBMS_TAXPAYER_FISCAL_CENTER = os.getenv("EBMS_TAXPAYER_FISCAL_CENTER", "DGC")
EBMS_TAXPAYER_ACTIVITY_SECTOR = os.getenv("EBMS_TAXPAYER_ACTIVITY_SECTOR", "Informatique")
EBMS_TAXPAYER_LEGAL_FORM = os.getenv("EBMS_TAXPAYER_LEGAL_FORM", "SPRL")
EBMS_DEFAULT_PAYMENT_TYPE = os.getenv("EBMS_DEFAULT_PAYMENT_TYPE", "4")
EBMS_DEFAULT_CURRENCY = os.getenv("EBMS_DEFAULT_CURRENCY", "BIF")
EBMS_DEFAULT_VAT_RATE = float(os.getenv("EBMS_DEFAULT_VAT_RATE", "0.18"))
EBMS_STOCK_MEASUREMENT_UNIT = os.getenv("EBMS_STOCK_MEASUREMENT_UNIT", "PCS")
EBMS_STOCK_COST_PRICE = float(os.getenv("EBMS_STOCK_COST_PRICE", "0"))
EBMS_STOCK_ENTRY_MOVEMENT_TYPE = os.getenv("EBMS_STOCK_ENTRY_MOVEMENT_TYPE", "EAU")
EBMS_STOCK_EXIT_MOVEMENT_TYPE = os.getenv("EBMS_STOCK_EXIT_MOVEMENT_TYPE", "SAU")
EBMS_STOCK_ADJUSTMENT_ENTRY_TYPE = os.getenv("EBMS_STOCK_ADJUSTMENT_ENTRY_TYPE", "EAJ")
EBMS_STOCK_ADJUSTMENT_EXIT_TYPE = os.getenv("EBMS_STOCK_ADJUSTMENT_EXIT_TYPE", "SAJ")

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

