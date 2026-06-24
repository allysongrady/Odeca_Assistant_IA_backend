from vison_app.modules.vision_institution.views import *
from vison_app.modules.vision_pilier.views import *
from vison_app.modules.vision_objectif.views import *
from vison_app.modules.vision_objectif_indicateur_effet.views import *
from vison_app.modules.vision_valuer_cible.views import *
from vison_app.modules.vision_indicateur_cible.views import *
from vison_app.modules.vision_variable_cible.views import *
from vison_app.modules.vision_agence_responsable.views import *
from vison_app.modules.vision_frequence.views import *
from vison_app.modules.vision_realisation.views import vision_realisationAPIView,RealisationStatParStatutAPIView,vision_statut_globalAPIView
from vison_app.modules.vision_realisation_preuve.views import vision_realisation_preuveAPIView
from vison_app.modules.vision_realisation_activite.views import vision_realisation_activiteAPIView
from vison_app.modules.vision_realisation_statut.views import vision_realisation_statutViewSet
from vison_app.modules.vision_glob_indicateur_cible.views import vision_glob_indicateur_cibleAPIView
from vison_app.modules.vision_glob_indicateur_effet.views import vision_glob_indicateur_effetAPIView
from vison_app.modules.vision_glob_pilier.views import vision_glob_pilierAPIView
from vison_app.modules.vision_glob_objectif.views import vision_glob_objectifAPIView
from vison_app.modules.vision_realisation_traitement.views import vision_realisation_traitementAPIView

from django.urls import path, include
from adrf import routers

router=routers.DefaultRouter()
router.register("vision_institution",vision_institutionAPIView,basename="vision_institution")
router.register("vision_pilier",vision_pilierAPIView,basename="vision_pilier")
router.register("vision_objectif",vision_objectifAPIView,basename="vision_objectif")
router.register("vision_objectif_indicateur_effet",vision_objectif_indicateur_effetAPIView,basename="vision_objectif_indicateur_effet")
router.register("vision_valuer_cible",vision_valuer_cibleAPIView,basename="vision_valuer_cible")
router.register("vision_indicateur_cible",vision_indicateur_cibleAPIView,basename="vision_indicateur_cible")
router.register("vision_variable_cible",vision_variable_cibleAPIView,basename="vision_variable_cible")
router.register("vision_agence_responsable",vision_agence_responsableViewSet,basename="vision_agence_responsable")
router.register("vision_frequence",vision_frequenceViewSet,basename="vision_frequence")
router.register("vision_realisation",vision_realisationAPIView,basename="vision_realisation")
router.register("vision_realisation_preuve",vision_realisation_preuveAPIView,basename="vision_realisation_preuve")
router.register("vision_realisation_activite",vision_realisation_activiteAPIView,basename="vision_realisation_activite")
router.register("vision_realisation_statut",vision_realisation_statutViewSet,basename="vision_realisation_statut")
router.register("vision_glob_indicateur_cible",vision_glob_indicateur_cibleAPIView,basename="vision_glob_indicateur_cible")
router.register("vision_glob_indicateur_effet",vision_glob_indicateur_effetAPIView,basename="vision_glob_indicateur_effet")
router.register("vision_glob_pilier",vision_glob_pilierAPIView,basename="vision_glob_pilier")
router.register("vision_glob_objectif",vision_glob_objectifAPIView,basename="vision_glob_objectif")
router.register("vision_realisation_traitement",vision_realisation_traitementAPIView,basename="vision_realisation_traitement")
urlpatterns = [
    # path('', include(router.urls)),

    path('realisations/statistiques_par_statut/', RealisationStatParStatutAPIView.as_view(), name='realisation-stat-par-statut'),
    path('vision/statistiques_globales/', vision_statut_globalAPIView.as_view(), name='vision_statut_globale'),
    path('get_vision_2040_2026/', get_vision_2040_2026, name='get_vision_2040_2026'),   
    path('insert_vision_2040_2026/', insert_vision_2040_2026, name='insert_vision_2040_2026'),
    path('institution-structure-complete/', get_institution_structure_complete, name='institution_structure_complete'),
]