from societe_app.modules.societe_module.views import SocieteModulesWithRoutesView ,societe_moduleAPIView
from societe_app.modules.societe_societe.views import societe_societeAPIView
from django.urls import path
from adrf import routers

router=routers.DefaultRouter()
router.register("societe_module",societe_moduleAPIView,basename="societe_moduleAPIView")
router.register("societe_societe",societe_societeAPIView,basename="societe_societeAPIView")

urlpatterns = [
    
    path('module_access_societe', SocieteModulesWithRoutesView.as_view(), name='SocieteModulesWithRoutesView'),
     
]