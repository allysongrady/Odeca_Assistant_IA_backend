from rest_framework_simplejwt.views import TokenRefreshView
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView ,SpectacularRedocView
from gestionUtilisateur.modules.PasswordResetOTP import views as views_pass
from django.urls import path
from adrf import routers

from gestionUtilisateur.modules.syst_type_acteur.views import syst_type_acteurAPIView

router=routers.DefaultRouter()

router.register("syst_type_acteur",syst_type_acteurAPIView)


urlpatterns = [
    
]