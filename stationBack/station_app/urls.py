from station_app.modules.station_station.views import *
from station_app.modules.syst_capteur.views import *
from station_app.modules.syst_produit.views import *
from station_app.modules.syst_capteur_statut.views import *
from station_app.modules.station_citerne.views import *
from station_app.modules.station_citerne_capteur.views import *
from station_app.modules.station_pompe.views import *
from station_app.modules.station_shift.views import *
from station_app.modules.station_devise.views import station_deviseAPIView
from station_app.modules.station_affectation.views import station_affectationAPIView
from station_app.modules.station_citerne_stock.views import station_citerne_stockAPIView
from station_app.modules.station_pompe_index_initial.views import station_pompe_index_initialAPIView
from station_app.modules.station_pompe_index_final.views import station_pompe_index_finalAPIView
from station_app.modules.station_prix_produit.views import station_prix_produitAPIView
from station_app.modules.station_citerne_stock_entree.views import station_citerne_stock_entreeAPIView
from station_app.modules.station_citerne_stock_sortie.views import station_citerne_stock_sortieAPIView
from station_app.modules.station_type_fournisseur.views import station_type_fournisseurAPIView
from station_app.modules.station_fournisseur.views import station_fournisseurAPIView
from station_app.modules.tdb_global_qte_stock.views import tdb_global_qte_stockAPIView,GetCaJournalierAPIView,VolumeVenduJourAPIView,TopCiterneEnRisqueAPIView
from station_app.modules.station_prix_produit_historique.views import station_prix_produit_historiqueAPIView
from station_app.modules.tdb_global_nb_c_s_p.views import tdb_global_nb_c_s_pAPIView
from station_app.modules.commercial_type_boutique.views import *
from station_app.modules.commercial_boutique.views import *
from station_app.modules.commercial_boutique_agent.views import *
from station_app.modules.commercial_produit_categorie.views import *
from station_app.modules.commercial_produit_sous_categorie.views import *
from station_app.modules.commercial_produit_unite_vente.views import *
from station_app.modules.commercial_commande_acha_type_depense.views import *
from station_app.modules.commercial_stock_in.views import *
from station_app.modules.commercial_commande_achat.views import *
from station_app.modules.commercial_commande_achat_produit.views import *
from station_app.modules.commercial_commande_achat_depense.views import *
from station_app.modules.commercial_catalogue_produit.views import *
from station_app.modules.commercial_stock_in_histo.views import commercial_stock_in_histoAPIView
from station_app.modules.commercial_vente.views import commercial_venteAPIView
from station_app.modules.commercial_vente_detail.views import *
from station_app.modules.commercial_vente_dette.views import *

from django.urls import path
from adrf import routers

router=routers.DefaultRouter()
router.register("commercial_commande_achat_depense",commercial_commande_achat_depenseAPIView,basename="commercial_commande_achat_depense")
router.register("commercial_catalogue_produit",commercial_catalogue_produitAPIView,basename="commercial_catalogue_produit")
router.register("commercial_commande_achat",commercial_commande_achatAPIView,basename="commercial_commande_achat")
router.register("commercial_commande_achat_produit",commercial_commande_achat_produitAPIView,basename="commercial_commande_achat_produit")
router.register("commercial_commande_acha_type_depense",commercial_commande_acha_type_depenseAPIView,basename="commercial_commande_acha_type_depense")
router.register("commercial_produit_unite_vente",commercial_produit_unite_venteAPIView,basename="commercial_produit_unite_vente")
router.register("commercial_produit_sous_categorie",commercial_produit_sous_categorieAPIView,basename="commercial_produit_sous_categorie")
router.register("commercial_produit_categorie",commercial_produit_categorieAPIView,basename="commercial_produit_categorie")
router.register("commercial_boutique",commercial_boutiqueAPIView,basename="commercial_boutique")
router.register("commercial_boutique_agent",commercial_boutique_agentAPIView,basename="commercial_boutique_agent")  
router.register("commercial_type_boutique",commercial_type_boutiqueAPIView,basename="commercial_type_boutique")
router.register("station_fournisseur",station_fournisseurAPIView,basename="station_fournisseur")
router.register("tdb_global_qte_stock",tdb_global_qte_stockAPIView,basename="tdb_global_qte_stock")
router.register("tdb_global_nb_c_s_p",tdb_global_nb_c_s_pAPIView,basename="tdb_global_nb_c_s_p")
router.register("station_station",station_stationAPIView,basename="station_station")
router.register("syst_capteur",syst_capteurAPIView,basename="syst_capteur")
router.register("syst_produit",syst_produitAPIView,basename="syst_produit")
router.register("syst_capteur_statut",syst_capteur_statutAPIView,basename="syst_capteur_statut")
router.register("station_citerne",station_citerneAPIView,basename="station_citerne")
router.register("station_citerne_capteur",station_citerne_capteurAPIView,basename="station_citerne_capteur")
router.register("station_pompe",station_pompeAPIView,basename="station_pompe")
router.register("station_shift",station_shiftAPIView,basename="station_shift")
router.register("station_devise",station_deviseAPIView,basename="station_deviseAPIView")
router.register("station_type_fournisseur",station_type_fournisseurAPIView,basename="station_type_fournisseur")

router.register("station_pompe_index_initial",station_pompe_index_initialAPIView,basename="station_pompe_index_initialAPIView")
router.register("station_pompe_index_final",station_pompe_index_finalAPIView,basename="station_pompe_index_finalAPIView")
router.register("station_prix_produit",station_prix_produitAPIView,basename="station_prix_produitAPIView")
router.register("station_citerne_stock",station_citerne_stockAPIView,basename="station_citerne_stockAPIView")
router.register("station_affectation",station_affectationAPIView,basename="station_affectationAPIView")
router.register("station_citerne_stock_entree",station_citerne_stock_entreeAPIView,basename="station_citerne_stock_entreeAPIView")
router.register("station_citerne_stock_sortie",station_citerne_stock_sortieAPIView,basename="station_citerne_stock_sortieAPIView")
router.register("station_prix_produit_historique",station_prix_produit_historiqueAPIView,basename="station_prix_produit_historiqueAPIView")
router.register("station_societe",station_societeAPIView,basename="station_societeAPIView")
router.register("commercial_stock_in",commercial_stock_inAPIView,basename="commercial_stock_inAPIView")
router.register("commercial_stock_in_histo",commercial_stock_in_histoAPIView,basename="commercial_stock_in_histoAPIView")
router.register("commercial_vente",commercial_venteAPIView,basename="commercial_vente")
router.register("commercial_vente_detail",commercial_vente_detailAPIView,basename="commercial_vente_detail")
router.register("commercial_vente_dette",commercial_vente_detteAPIView,basename="commercial_vente_dette")

urlpatterns = [
    
    path("ca_journalier/", GetCaJournalierAPIView.as_view()),
    path("volume_vendu_du_jour/", VolumeVenduJourAPIView.as_view()),
    path("top-citerne-risque/", TopCiterneEnRisqueAPIView.as_view()),
    path("point_de_vente_stats/", point_de_vente_statsAPIView.as_view()),
    path("chiffre_affaire_stats/", chiffre_affaire_statsAPIView.as_view()),
    path("mouvement_stock_stats/", MouvementStockAPIView.as_view()),
    path("histogramme_stats/", HistogrammeStockAPIView.as_view()),
    path("first_case_commande_achat/",first_case_commande_achat),
    # path("station_societe/<int:station_id>/", StationWithSocieteAPIView.as_view()),
    # path("station_societe/", AllStationsWithSocieteAPIView.as_view()),
    
]
