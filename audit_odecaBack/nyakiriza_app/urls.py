from django.urls import path
from rest_framework import routers

from nyakiriza_app.modules.logistique_chauffeur.views import LogistiqueChauffeurAPIView
from nyakiriza_app.modules.fournisseur.views import fournisseurAPIView
from nyakiriza_app.modules.devises.views import DeviseAPIView
from .views import EquipementAPIView, StatutEquipementAPIView, TypeEquipementAPIView
from nyakiriza_app.modules.site_status.views import site_statusAPIView
from nyakiriza_app.modules.statut_projet.views import statut_projetAPIView
from nyakiriza_app.modules.type_bailleur.views import type_bailleurAPIView
from nyakiriza_app.modules.bailleur.views import bailleurAPIView
from nyakiriza_app.modules.project.views import projectAPIView
from nyakiriza_app.modules.site_type.views import site_typeAPIView
from nyakiriza_app.modules.source_energie.views import source_energieAPIView
from nyakiriza_app.modules.statut_commande.views import StatutCommandeAPIView
from nyakiriza_app.modules.commande.views import CommandeAPIView
from nyakiriza_app.modules.mouvement_stock.views import MouvementStockAPIView
from nyakiriza_app.modules.stock.views import StockAPIView
from nyakiriza_app.modules.equipements.views import equipementsAPIView
from nyakiriza_app.modules.entrepots.views import EntrepotAPIView

router = routers.DefaultRouter()
router.register("site_status", site_statusAPIView)
router.register("statut_projet", statut_projetAPIView)
router.register("type_bailleur", type_bailleurAPIView)
router.register("bailleur", bailleurAPIView)
router.register("project", projectAPIView)
router.register("site_type", site_typeAPIView)
router.register("source_energie", source_energieAPIView)
router.register("type_equipement", TypeEquipementAPIView, basename="type_equipement")
router.register("statut_equipement", StatutEquipementAPIView, basename="statut_equipement")
router.register("equipements", EquipementAPIView, basename="equipements")
router.register("statut_commande", StatutCommandeAPIView, basename="statut_commande")
router.register("commande", CommandeAPIView, basename="commande")
router.register("mouvement_stock", MouvementStockAPIView, basename="mouvement_stock")
router.register("stock", StockAPIView, basename="stock")
router.register("devises", DeviseAPIView)
router.register("fournisseur", fournisseurAPIView)
router.register("equipements", equipementsAPIView)
router.register("entrepots", EntrepotAPIView, basename="entrepots")
router.register("logistique_chauffeur", LogistiqueChauffeurAPIView)


urlpatterns = [
    # Kobo webhook
    # path("kobo/observation/", kobo_observation_ingest, name="kobo_observation_ingest"),
]
