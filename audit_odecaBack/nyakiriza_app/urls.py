from django.urls import path
from rest_framework import routers

from nyakiriza_app.modules.logistique_chauffeur.views import LogistiqueChauffeurAPIView
from nyakiriza_app.modules.fournisseur.views import fournisseurAPIView
from nyakiriza_app.modules.devises.views import DeviseAPIView
from .views import StatutEquipementAPIView, TypeEquipementAPIView, TypeMouvementAPIView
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
from nyakiriza_app.modules.sites.views import sitesAPIView
from nyakiriza_app.modules.mission_logistique.views import MissionLogistiqueAPIView
from nyakiriza_app.modules.mission_equipements_transportes.views import MissionEquipementsTransportesAPIView
from nyakiriza_app.modules.logistique_vehicule.views import LogistiqueVehiculeAPIView
from nyakiriza_app.modules.installation_kit_starlink_json.views import InsattationKitStarlinkJsonAPIView,installation_kit_starlink_json_insert


# Nouveaux modules NYAKIRIZA
from nyakiriza_app.modules.province.view import ProvinceAPIView
from nyakiriza_app.modules.district.view import DistrictAPIView
from nyakiriza_app.modules.commune.view import CommuneAPIView
from nyakiriza_app.modules.sites_nyakiriza.view import SiteAPIView
from nyakiriza_app.modules.site_reference.view import SiteReferenceAPIView
from nyakiriza_app.modules.installation.view import InstallationAPIView
from nyakiriza_app.modules.fiche_acceptation.view import FicheAcceptationAPIView
from nyakiriza_app.modules.installateur.view import InstallateurAPIView


router = routers.DefaultRouter()
router.register("site_status", site_statusAPIView)
router.register("installation_kit_starlink_json", InsattationKitStarlinkJsonAPIView)
router.register("statut_projet", statut_projetAPIView)
router.register("type_bailleur", type_bailleurAPIView)
router.register("bailleur", bailleurAPIView)
router.register("project", projectAPIView)
router.register("site_type", site_typeAPIView)
router.register("source_energie", source_energieAPIView)
router.register("type_equipement", TypeEquipementAPIView, basename="type_equipement")
router.register("type_mouvement", TypeMouvementAPIView, basename="type_mouvement")
router.register("statut_equipement", StatutEquipementAPIView, basename="statut_equipement")
router.register("statut_commande", StatutCommandeAPIView, basename="statut_commande")
router.register("commande", CommandeAPIView, basename="commande")
router.register("mouvement_stock", MouvementStockAPIView, basename="mouvement_stock")
router.register("stock", StockAPIView, basename="stock")
router.register("devises", DeviseAPIView)
router.register("fournisseur", fournisseurAPIView)
router.register("equipements", equipementsAPIView)
router.register("entrepots", EntrepotAPIView, basename="entrepots")
router.register("logistique_chauffeur", LogistiqueChauffeurAPIView)
router.register("sites", sitesAPIView)
router.register("mission_logistique", MissionLogistiqueAPIView)
router.register("logistique_vehicule", LogistiqueVehiculeAPIView)
router.register("mission_equipements_transportes", MissionEquipementsTransportesAPIView)


# Enregistrement des nouveaux routers
router.register("provinces", ProvinceAPIView, basename="provinces")
router.register("districts", DistrictAPIView, basename="districts")
router.register("communes", CommuneAPIView, basename="communes")
router.register("sites_nyakiriza", SiteAPIView, basename="sites_nyakiriza")
router.register("site_references", SiteReferenceAPIView, basename="site_references")
router.register("installations", InstallationAPIView, basename="installations")
router.register("fiches_acceptation", FicheAcceptationAPIView, basename="fiches_acceptation")
router.register("installateurs", InstallateurAPIView, basename="installateurs")

urlpatterns = [
    # Kobo webhook
    path("kobo/installation_kit_starlink_json_insert/", installation_kit_starlink_json_insert, name="installation_kit_starlink_json"),
]
