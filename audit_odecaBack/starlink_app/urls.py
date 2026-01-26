from django.urls import path, include
from adrf import routers
from .modules.starlink_type_client.views import StarlinkTypeClientAPIView
from .modules.starlink_client.views import StarlinkClientAPIView
from .modules.starlink_notification.views import *

router = routers.DefaultRouter()
router.register("starlink_type_client", StarlinkTypeClientAPIView)
router.register("starlink_client", StarlinkClientAPIView)
router.register("starlink_notification", starlink_notificationAPIView)

urlpatterns = [
    path('', include(router.urls)),
    
    # path('cron_job_notification_client', cron_job_notification_client, name='cron_job_notification_client'),

]
