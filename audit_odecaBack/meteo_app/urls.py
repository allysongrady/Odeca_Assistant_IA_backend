
from django.urls import path, include
from adrf import routers

router=routers.DefaultRouter()

urlpatterns = [
    path('', include(router.urls)),
]