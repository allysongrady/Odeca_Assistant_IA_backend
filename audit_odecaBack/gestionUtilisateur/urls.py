from rest_framework_simplejwt.views import TokenRefreshView
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView ,SpectacularRedocView

from gestionUtilisateur.modules.droit_access.views import droit_accessAPIView
from gestionUtilisateur.modules.admin_user.views import AdminUserViewSet
from gestionUtilisateur.modules.admin_profil_user.views import admin_profil_userAPIView
from gestionUtilisateur.modules.module.views import moduleAPIView 
from gestionUtilisateur.modules.module_route.views import module_routeAPIView
from gestionUtilisateur.modules.PasswordResetOTP import views as views_pass
from django.urls import path, include
from adrf import routers


router=routers.DefaultRouter()

router.register("module",moduleAPIView)
router.register("module_route",module_routeAPIView)
router.register("admin_profil_user", admin_profil_userAPIView)
router.register("admin_user", AdminUserViewSet)
router.register("droit_access", droit_accessAPIView)



urlpatterns = [
    path('', include(router.urls)),
]