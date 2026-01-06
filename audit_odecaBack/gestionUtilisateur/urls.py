from rest_framework_simplejwt.views import TokenRefreshView
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView ,SpectacularRedocView
from gestionUtilisateur.modules.module.views import moduleAPIView 
from gestionUtilisateur.modules.module_route.views import module_routeAPIView
from gestionUtilisateur.modules.PasswordResetOTP import views as views_pass
from django.urls import path, include
from adrf import routers


router=routers.DefaultRouter()

router.register("module",moduleAPIView)
router.register("module_route",module_routeAPIView)



urlpatterns = [
    path('', include(router.urls)),
]