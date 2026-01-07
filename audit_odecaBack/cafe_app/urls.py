from rest_framework_simplejwt.views import TokenRefreshView
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView ,SpectacularRedocView

from cafe_app.modules.cafe_site_proprio.views import cafe_site_proprioAPIView
from cafe_app.modules.cafe_region.views import cafe_regionAPIView
from cafe_app.modules.cafe_site_achat.views import cafe_site_achatAPIView
from cafe_app.modules.cafe_site.views import cafe_siteAPIView
from cafe_app.modules.cafe_site_type.views import cafe_site_typeAPIView
from cafe_app.modules.cafe_champs.views import cafe_champsAPIView
from cafe_app.modules.cafe_cafeiculteur.views import *

from django.urls import path, include
from adrf import routers


router=routers.DefaultRouter()

router.register("cafe_site_type",cafe_site_typeAPIView)
router.register("cafe_cafeiculteur",cafe_cafeiculteurAPIView)
router.register("cafe_champs",cafe_champsAPIView)
router.register("cafe_site",cafe_siteAPIView)
router.register("cafe_site_achat",cafe_site_achatAPIView)
router.register("cafe_region",cafe_regionAPIView)
router.register("cafe_site_proprio",cafe_site_proprioAPIView)



urlpatterns = [
    path('', include(router.urls)),
]