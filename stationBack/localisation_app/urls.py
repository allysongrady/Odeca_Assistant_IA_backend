from django.urls import path
from localisation_app.modules.syst_fonction.views import SystFonctionViewSet
from adrf import routers

router=routers.DefaultRouter()
router.register("syst_fonction",SystFonctionViewSet)


urlpatterns = [
    # path('get_region_communes_with_region/', get_region_communes_with_communes, name='get_region_communes_with_communes'),
]