from rest_framework import routers

from .views import EquipementAPIView, StatutEquipementAPIView, TypeEquipementAPIView


router = routers.DefaultRouter()
router.register("type_equipement", TypeEquipementAPIView, basename="type_equipement")
router.register("statut_equipement", StatutEquipementAPIView, basename="statut_equipement")
router.register("equipements", EquipementAPIView, basename="equipements")

urlpatterns = []
