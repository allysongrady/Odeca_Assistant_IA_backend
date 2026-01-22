from django.urls import path, include
from adrf import routers
from .modules.starlink_type_client.views import StarlinkTypeClientAPIView
from .modules.starlink_client.views import StarlinkClientAPIView

router = routers.DefaultRouter()
router.register("starlink_type_client", StarlinkTypeClientAPIView)
router.register("starlink_client", StarlinkClientAPIView)

urlpatterns = [
    path('', include(router.urls)),
]
