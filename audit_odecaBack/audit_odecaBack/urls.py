# from django.conf import settings
# from django.urls import path,include
# from django.conf.urls.static import static
# from gestionUtilisateur.urls import router as user_router
# from cafe_app.urls import router as cafe_app_router
# from localisation_app.urls import router as localisation_app_router
# from societe_app.urls import router as societe_app_router
# from osint_app.urls import router as osint_app_router
# from vison_app.urls import router as vison_app_router
# from starlink_app.urls import router as starlink_app_router
# from meteo_app.urls import router as meteo_app_router

# from rest_framework import routers
# from .schema_views import (
#     CustomSpectacularAPIView,
#     CustomSpectacularSwaggerView,
#     CustomSpectacularRedocView,
#     SchemaRedirectToSwaggerView,
# )

# router=routers.DefaultRouter()
# router.registry.extend(user_router.registry)
# router.registry.extend(cafe_app_router.registry)
# router.registry.extend(localisation_app_router.registry)
# router.registry.extend(societe_app_router.registry)
# router.registry.extend(osint_app_router.registry)
# router.registry.extend(vison_app_router.registry)
# router.registry.extend(starlink_app_router.registry)
# router.registry.extend(meteo_app_router.registry)


# urlpatterns = [
#     path('', include(router.urls)),
#     path('', include('gestionUtilisateur.urls')),
#     path('', include('cafe_app.urls')),
#     path('', include('vison_app.urls')),
#     path('', include('localisation_app.urls')),
#     path('', include('societe_app.urls')),
#     path('', include('osint_app.urls')),
#     path('starlink/', include('starlink_app.urls')),
#     path('meteo/', include('meteo_app.urls')),
    
#     # Documentation API
#     path('api/schema/', CustomSpectacularAPIView.as_view(), name='schema'),
#     path('api/docs/', CustomSpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
#     path('api/redoc/', CustomSpectacularRedocView.as_view(url_name='schema'), name='redoc'),

#     # Documentation API V2 : /schema/ en navigateur → Swagger UI, sinon schéma JSON
#     path('audit_odeca/api/V2/schema/', SchemaRedirectToSwaggerView.as_view(), name='schema-v2'),
#     path('audit_odeca/api/V2/swagger/', CustomSpectacularSwaggerView.as_view(url_name='schema-v2'), name='swagger-ui-v2'),
#     path('audit_odeca/api/V2/redoc/', CustomSpectacularRedocView.as_view(url_name='schema-v2'), name='redoc-v2'),

# ]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


from django.conf import settings
from django.urls import path, include
from django.conf.urls.static import static

from gestionUtilisateur.urls import router as user_router
from cafe_app.urls import router as cafe_app_router
from localisation_app.urls import router as localisation_app_router
from societe_app.urls import router as societe_app_router
from osint_app.urls import router as osint_app_router
from vison_app.urls import router as vison_app_router
from starlink_app.urls import router as starlink_app_router
from meteo_app.urls import router as meteo_app_router

from rest_framework import routers
from .schema_views import (
    CustomSpectacularAPIView,
    CustomSpectacularSwaggerView,
    CustomSpectacularRedocView,
    SchemaRedirectToSwaggerView,
)

# ── Router central : on fusionne tous les registries ──────────────────────────
router = routers.DefaultRouter()
router.registry.extend(user_router.registry)
router.registry.extend(cafe_app_router.registry)
router.registry.extend(localisation_app_router.registry)
router.registry.extend(societe_app_router.registry)
router.registry.extend(osint_app_router.registry)
router.registry.extend(vison_app_router.registry)
router.registry.extend(starlink_app_router.registry)
router.registry.extend(meteo_app_router.registry)

urlpatterns = [
    # ── Toutes les routes ViewSet via le router central UNIQUEMENT ─────────────
    # path('', include(router.urls)),

    # ── URLs non-router de chaque app (vues custom, auth, webhooks…) ──────────
    # ⚠️  Ces fichiers urls.py d'app NE doivent PAS appeler router.urls eux-mêmes
    path('', include('gestionUtilisateur.urls')),
    path('', include('cafe_app.urls')),
    path('', include('vison_app.urls')),
    path('', include('localisation_app.urls')),
    path('', include('societe_app.urls')),
    path('', include('osint_app.urls')),
    path('starlink/', include('starlink_app.urls')),
    path('meteo/', include('meteo_app.urls')),

    # ── Documentation API ──────────────────────────────────────────────────────
    path('api/schema/',  CustomSpectacularAPIView.as_view(),  name='schema'),
    path('api/docs/',    CustomSpectacularSwaggerView.as_view(url_name='schema'),  name='swagger-ui'),
    path('api/redoc/',   CustomSpectacularRedocView.as_view(url_name='schema'),    name='redoc'),

    path('audit_odeca/api/V2/schema/',   SchemaRedirectToSwaggerView.as_view(),                       name='schema-v2'),
    path('audit_odeca/api/V2/swagger/',  CustomSpectacularSwaggerView.as_view(url_name='schema-v2'),  name='swagger-ui-v2'),
    path('audit_odeca/api/V2/redoc/',    CustomSpectacularRedocView.as_view(url_name='schema-v2'),     name='redoc-v2'),

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)