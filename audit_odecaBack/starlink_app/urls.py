from django.urls import path, include
from rest_framework import routers

from starlink_app.modules.starlink_echeance.views import starlink_echeanceAPIView
from starlink_app.modules.starlink_type_notification.views import starlink_type_notificationAPIView
from starlink_app.modules.starlink_notification_request.views import starlink_notification_requestAPIView
from .modules.starlink_type_client.views import StarlinkTypeClientAPIView
from .modules.starlink_client.views import StarlinkClientAPIView
from .modules.starlink_notification.views import *
from .modules.type_client.views import TypeClientAPIView
from .modules.statut_contact_client.views import StatutContactClientAPIView
from .modules.contact_client.views import ContactClientAPIView
from .modules.historique_contact_client.views import HistoriqueContactClientAPIView
from .modules.contact_client_json.views import ContactClientJsonAPIView
from .modules.starlink_type_kit.views import StarlinkTypeKitAPIView
from .modules.starlink_type_abonnement.views import StarlinkTypeAbonnementAPIView
from .modules.starlink_client_kit_abonnement.views import StarlinkClientKitAbonnementAPIView
from .modules.starlink_abonnement_paiement.views import StarlinkAbonnementPaiementAPIView

router = routers.DefaultRouter()
router.register("starlink_type_client", StarlinkTypeClientAPIView)
router.register("starlink_client", StarlinkClientAPIView)
router.register("starlink_notification", starlink_notificationAPIView)
router.register("type_client", TypeClientAPIView)
router.register("statut_contact_client",StatutContactClientAPIView)
router.register("contact_client", ContactClientAPIView, basename="contact_client")
router.register("historique_contact_client", HistoriqueContactClientAPIView, basename="historique_contact_client")
router.register("contact_client_json",ContactClientJsonAPIView)
router.register("starlink_type_kit", StarlinkTypeKitAPIView)
router.register("starlink_type_abonnement", StarlinkTypeAbonnementAPIView)
router.register("starlink_client_kit_abonnement", StarlinkClientKitAbonnementAPIView)
router.register("starlink_abonnement_paiement", StarlinkAbonnementPaiementAPIView)
router.register("starlink_notification_request", starlink_notification_requestAPIView)
router.register("starlink_type_notification", starlink_type_notificationAPIView)
router.register("starlink_echeance", starlink_echeanceAPIView)

urlpatterns = [
    path('', include(router.urls)),
    path('cron_job_notification_client/', cron_job_notification_client, name='cron_job_notification_client'),
    # path('preview_pdf/', preview_pdf, name='preview_pdf'),

]

