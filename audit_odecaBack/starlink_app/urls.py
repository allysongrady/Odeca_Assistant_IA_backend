from django.urls import path, include
from adrf import routers
from .modules.starlink_type_client.views import StarlinkTypeClientAPIView

router = routers.DefaultRouter()
router.register("starlink_type_client", StarlinkTypeClientAPIView)

urlpatterns = [
    path('', include(router.urls)),
]
