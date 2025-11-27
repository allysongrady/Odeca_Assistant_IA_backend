from django.conf import settings
from django.urls import path,include
from django.conf.urls.static import static
from gestionUtilisateur.urls import router as user_router
from localisation_app.urls import router as localisation_app_router
from rest_framework import routers

router=routers.DefaultRouter()
router.registry.extend(localisation_app_router.registry)
router.registry.extend(user_router.registry)


urlpatterns = [
    path('', include(router.urls)),
    path('', include('gestionUtilisateur.urls')),
    path('', include('localisation_app.urls')),
  
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
