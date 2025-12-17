
from .models import societe_module
from mixin import DynamicExpandMixin,CustomPagination
from rest_flex_fields.views import FlexFieldsModelViewSet
from django_filters.rest_framework import DjangoFilterBackend as FB
from .serialisers import J_societe_moduleSerializers,I_societe_moduleSerializers

from adrf.views import APIView
from rest_framework import status
from asgiref.sync import sync_to_async
from rest_framework.response import Response
from gestionUtilisateur.modules.module_route.models import module_route
from .models import societe_module

class societe_moduleAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = societe_module.objects.all().order_by('-id')
    serializer_class_read =J_societe_moduleSerializers
    serializer_class_write=I_societe_moduleSerializers
    filter_backends = [FB]
    pagination_class=CustomPagination
    filterset_fields = ["module_id","code_societe"]
    permit_list_expands = ['module_id']
    
    
class SocieteModulesWithRoutesView(APIView):
    async def get(self, request):

        code_societe = request.query_params.get("code_societe")
        if not code_societe:
            return Response({"error": "code_societe est obligatoire"},status=status.HTTP_400_BAD_REQUEST)

        sm_qs = societe_module.objects.filter(code_societe=code_societe).select_related("module_id")
        societe_modules = await sync_to_async(list)(sm_qs)

        module_ids = [
            sm.module_id.module_id
            for sm in societe_modules
            if sm.module_id is not None
        ]

        if not module_ids:
            return Response([], status=status.HTTP_200_OK)

        # 2) Récupérer toutes les routes liées aux modules
        route_qs = module_route.objects.filter(
            module_id__in=module_ids
        ).select_related("module_id").order_by("module_id")

        routes = await sync_to_async(list)(route_qs)

        # 3) Regrouper par module
        module_map = {}

        for route in routes:
            mod = route.module_id
            mid = mod.module_id

            if mid not in module_map:
                module_map[mid] = {
                    "module_descr": mod.module_descr,
                    "path": mod.path,
                    "icon": mod.icon,
                    "routes": []
                }

            module_map[mid]["routes"].append({
                "nom_route": route.nom_route,
                "path": route.path,
                "collect": route.collect
            })

        # SORTIE LIST
        result = list(module_map.values())

        return Response(result, status=status.HTTP_200_OK)
