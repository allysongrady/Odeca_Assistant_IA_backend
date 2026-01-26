from django.urls import path, include
from adrf import routers
from .modules.starlink_type_client.views import StarlinkTypeClientAPIView
from .modules.starlink_client.views import StarlinkClientAPIView
from .modules.starlink_notification.views import *
from .modules.type_client.views import TypeClientAPIView
from .modules.statut_contact_client.views import StatutContactClientAPIView
from .modules.contact_client.views import ContactClientAPIView
from .modules.historique_contact_client.views import HistoriqueContactClientAPIView
from .modules.contact_client_json.views import ContactClientJsonAPIView

router = routers.DefaultRouter()
router.register("starlink_type_client", StarlinkTypeClientAPIView)
router.register("starlink_client", StarlinkClientAPIView)
router.register("starlink_notification", starlink_notificationAPIView)
router.register("type_client", TypeClientAPIView)
router.register("statut_contact_client",StatutContactClientAPIView)
router.register("contact_client", ContactClientAPIView)
router.register("historique_contact_client",HistoriqueContactClientAPIView)
router.register("contact_client_json",ContactClientJsonAPIView)

urlpatterns = [
    path('', include(router.urls)),
    
    path('cron_job_notification_client/', cron_job_notification_client, name='cron_job_notification_client'),

]
