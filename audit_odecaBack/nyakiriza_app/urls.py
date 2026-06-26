from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from adrf import routers

from nyakiriza_app.modules.site_status.views import site_statusAPIView
from nyakiriza_app.modules.statut_projet.views import statut_projetAPIView
from nyakiriza_app.modules.type_bailleur.views import type_bailleurAPIView
from nyakiriza_app.modules.bailleur.views import bailleurAPIView
from nyakiriza_app.modules.project.views import projectAPIView
from nyakiriza_app.modules.site_type.views import site_typeAPIView
from nyakiriza_app.modules.source_energie.views import source_energieAPIView



router=routers.DefaultRouter()
router.register("site_status", site_statusAPIView)
router.register("statut_projet", site_statusAPIView)
router.register("type_bailleur", type_bailleurAPIView)
router.register("bailleur", bailleurAPIView)
router.register("project", projectAPIView)
router.register("site_type", site_typeAPIView)
router.register("source_energie", source_energieAPIView)
 

urlpatterns = [
    # Kobo webhook
    # path("kobo/observation/", kobo_observation_ingest, name="kobo_observation_ingest"),
    

]

# ──────────────────────────────────────────────────────────────────────────────
# Servir les fichiers média en développement (DEBUG=True)
# En production : laisser Nginx/Apache servir MEDIA_ROOT directement
# ──────────────────────────────────────────────────────────────────────────────
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
from rest_framework import routers

from .views import EquipementAPIView, StatutEquipementAPIView, TypeEquipementAPIView


router = routers.DefaultRouter()
router.register("type_equipement", TypeEquipementAPIView, basename="type_equipement")
router.register("statut_equipement", StatutEquipementAPIView, basename="statut_equipement")
router.register("equipements", EquipementAPIView, basename="equipements")

urlpatterns = []
