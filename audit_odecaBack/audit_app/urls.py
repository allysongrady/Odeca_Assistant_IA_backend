from rest_framework_simplejwt.views import TokenRefreshView
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView ,SpectacularRedocView

from audit_app.modules.test_user.views import test_userAPIView

from django.urls import path, include
from adrf import routers


router=routers.DefaultRouter()

router.register("test_user",test_userAPIView)



urlpatterns = [
    path('', include(router.urls)),
]