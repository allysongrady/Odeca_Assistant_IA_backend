# from rest_framework_simplejwt.views import TokenRefreshView
# from drf_spectacular.views import SpectacularSwaggerView, SpectacularRedocView
# from audit_odecaBack.schema_views import SchemaRedirectToSwaggerView

# from gestionUtilisateur.modules.droit_access.views import droit_accessAPIView, get_droit_et_acceer_aux_modules,ModulesWithRoutesView,ModulesWithRoutesView2
# from gestionUtilisateur.modules.admin_user.views import AdminUserViewSet,insert_admin_user,admin_user_delete_update,change_password_admin,CustomTokenObtainPairView,update_admin_user_client
# from gestionUtilisateur.modules.admin_profil_user.views import admin_profil_userAPIView
# from gestionUtilisateur.modules.module.views import moduleAPIView
# from gestionUtilisateur.modules.module_route.views import module_routeAPIView
# from gestionUtilisateur.modules.PasswordResetOTP import views as views_pass
# from django.urls import path, include
# from adrf import routers


# router=routers.DefaultRouter()

# router.register("module",moduleAPIView)
# router.register("module_route",module_routeAPIView)
# router.register("admin_profil_user", admin_profil_userAPIView)
# router.register("admin_user", AdminUserViewSet)
# router.register("droit_access", droit_accessAPIView)



# urlpatterns = [
#     path('audit_odeca/api/V2/schema/', SchemaRedirectToSwaggerView.as_view(), name='schema'),
#     path('audit_odeca/api/V2/swagger/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
#     path('audit_odeca/api/V2/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
#     path('api/login/fa2a3293-533b-4788-a2f0-0b04f7fdf260', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),

#     path('api/refresh/token/4788-a2f0-0b04f7fdf260-fa2a3293-533b', TokenRefreshView.as_view(), name='token_refresh'),
#     path('change_password_admin',change_password_admin ),
#     path('insert_admin_user/',insert_admin_user ),
#     path('admin_user_delete_update/<int:pk>/',admin_user_delete_update,name='admin_user_delete_update' ),
#     path('update_admin_user_client/', update_admin_user_client, name='update_admin_user_client'),
#     path("get_droit_et_acceer_aux_modules",get_droit_et_acceer_aux_modules.as_view(),name='get_droit_et_acceer_aux_modules'),
#     path("get_access/", ModulesWithRoutesView.as_view(), name='get_modules_with_routes'),
#     path("module_access_admin/", ModulesWithRoutesView2.as_view(), name='ModulesWithRoutesView2'),

#     path('api/forgot-password/request/', views_pass.forgot_password_request, name='forgot_password_request'),
#     path('api/forgot-password/verify-otp/', views_pass.verify_otp, name='verify_otp'),
#     path('api/forgot-password/resend-otp/', views_pass.resend_otp, name='resend_otp'),
#     path('api/forgot-password/reset/', views_pass.reset_password, name='reset_password'),
# ]


from rest_framework_simplejwt.views import TokenRefreshView
from adrf import routers

from gestionUtilisateur.modules.droit_access.views import (
    droit_accessAPIView,
    get_droit_et_acceer_aux_modules,
    ModulesWithRoutesView,
    ModulesWithRoutesView2,
)
from gestionUtilisateur.modules.admin_user.views import (
    AdminUserViewSet,
    insert_admin_user,
    admin_user_delete_update,
    change_password_admin,
    CustomTokenObtainPairView,
    update_admin_user_client,
)
from gestionUtilisateur.modules.admin_profil_user.views import admin_profil_userAPIView
from gestionUtilisateur.modules.module.views import moduleAPIView
from gestionUtilisateur.modules.module_route.views import module_routeAPIView
from gestionUtilisateur.modules.PasswordResetOTP import views as views_pass
from django.urls import path

# ── Router local : uniquement pour l'export vers urls.py principal ────────────
# ⚠️  NE PAS ajouter router.urls dans urlpatterns ici
router = routers.DefaultRouter()
router.register("module",             moduleAPIView)
router.register("module_route",       module_routeAPIView)
router.register("admin_profil_user",  admin_profil_userAPIView)
router.register("admin_user",         AdminUserViewSet)
router.register("droit_access",       droit_accessAPIView)

# ── URLs custom uniquement (pas de router.urls, pas de schema/swagger dupliqués)
urlpatterns = [
    # Auth
    path(
        'api/login/fa2a3293-533b-4788-a2f0-0b04f7fdf260',
        CustomTokenObtainPairView.as_view(),
        name='token_obtain_pair',
    ),
    path(
        'api/refresh/token/4788-a2f0-0b04f7fdf260-fa2a3293-533b',
        TokenRefreshView.as_view(),
        name='token_refresh',
    ),

    # Gestion utilisateurs
    path('change_password_admin',                  change_password_admin),
    path('insert_admin_user/',                     insert_admin_user),
    path('admin_user_delete_update/<int:pk>/',     admin_user_delete_update, name='admin_user_delete_update'),
    path('update_admin_user_client/',              update_admin_user_client, name='update_admin_user_client'),

    # Droits & modules
    path('get_droit_et_acceer_aux_modules',        get_droit_et_acceer_aux_modules.as_view(), name='get_droit_et_acceer_aux_modules'),
    path('get_access/',                            ModulesWithRoutesView.as_view(),            name='get_modules_with_routes'),
    path('module_access_admin/',                   ModulesWithRoutesView2.as_view(),           name='ModulesWithRoutesView2'),

    # Mot de passe oublié / OTP
    path('api/forgot-password/request/',           views_pass.forgot_password_request, name='forgot_password_request'),
    path('api/forgot-password/verify-otp/',        views_pass.verify_otp,              name='verify_otp'),
    path('api/forgot-password/resend-otp/',        views_pass.resend_otp,              name='resend_otp'),
    path('api/forgot-password/reset/',             views_pass.reset_password,          name='reset_password'),
]