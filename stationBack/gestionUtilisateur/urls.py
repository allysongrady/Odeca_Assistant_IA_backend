from gestionUtilisateur.modules.admin_user.views import get_secretireView, get_secretireView2,insert_admin_user,admin_user_delete_update, AdminUserViewSet,change_password_admin,CustomTokenObtainPairView
from gestionUtilisateur.modules.admin_profil_user.views import admin_profil_userAPIView
from gestionUtilisateur.modules.module_route.views import module_routeAPIView
from gestionUtilisateur.modules.module_.views import moduleAPIView
from gestionUtilisateur.modules.droit_access.views import droit_accessAPIView,get_droit_et_acceer_aux_modules,ModulesWithRoutesView,ModulesWithRoutesView2
from rest_framework_simplejwt.views import TokenRefreshView
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView ,SpectacularRedocView
from gestionUtilisateur.modules.PasswordResetOTP import views as views_pass
from gestionUtilisateur.modules.UserAPIKey.views import *
from django.urls import path, re_path
from adrf import routers


router=routers.DefaultRouter()
router.register("admin_user",AdminUserViewSet)
router.register("admin_profil_user",admin_profil_userAPIView)
router.register("module",moduleAPIView)
router.register("module_route",module_routeAPIView)
router.register("droit_access",droit_accessAPIView)
router.register("api_key",user_api_keyAPIView)



urlpatterns = [
    
    path('station/api/V2/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('station/api/V2/swagger/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('station/api/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
    path('api/login/fa2a3293-533b-4788-a2f0-0b04f7fdf260', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/refresh/token/4788-a2f0-0b04f7fdf260-fa2a3293-533b', TokenRefreshView.as_view(), name='token_refresh'),
    path('change_password_admin',change_password_admin ),
    path('insert_admin_user/',insert_admin_user ),
    path('admin_user_delete_update/<int:pk>/',admin_user_delete_update,name='admin_user_delete_update' ),
    path("get_droit_et_acceer_aux_modules",get_droit_et_acceer_aux_modules.as_view(),name='get_droit_et_acceer_aux_modules'),
    path("get_secretaire/",get_secretireView.as_view(),name='get_secretireView'),
    path("get_profil_secretaire/",get_secretireView2.as_view(),name='get_secretireView2'),
    re_path("get_access/", ModulesWithRoutesView.as_view(), name='get_modules_with_routes'),
    re_path("module_access_admin/", ModulesWithRoutesView2.as_view(), name='ModulesWithRoutesView2'),
    
    path('api/forgot-password/request/', views_pass.forgot_password_request, name='forgot_password_request'),
    path('api/forgot-password/verify-otp/', views_pass.verify_otp, name='verify_otp'),
    path('api/forgot-password/resend-otp/', views_pass.resend_otp, name='resend_otp'),
    path('api/forgot-password/reset/', views_pass.reset_password, name='reset_password'),
    
]