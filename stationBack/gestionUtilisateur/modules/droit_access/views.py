
from adrf.views import APIView
from .models import droit_access
from rest_framework import status
from asgiref.sync import sync_to_async
from rest_framework.response import Response
from mixin import DynamicExpandMixin,CustomPagination
from rest_flex_fields.views import FlexFieldsModelViewSet
from django_filters.rest_framework import DjangoFilterBackend as FB
from gestionUtilisateur.modules.module_route.models import module_route
from .serialisers import I_droit_accessSerializers,J_droit_accessSerializers
class droit_accessAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = droit_access.objects.all().order_by()
    serializer_class_read=J_droit_accessSerializers
    serializer_class_write=I_droit_accessSerializers
    filter_backends =[FB]
    pagination_class=CustomPagination
    
    filterset_fields = [
    'code_societe',
    'module_id',
    'module_route_id',
    'module_route_id__module_id',
    'profil_id',
    "fonction_id",
    ]

    permit_list_expands = [
        'module_id',
        'module_route_id',
        'module_route_id.module_id',
        'profil_id',
        "fonction_id",
    ]
    
    def get_serializer_class(self):
        if hasattr(self, 'serializer_class_read') and hasattr(self, 'serializer_class_write'):
            if self.request.method in ['GET', 'HEAD']:
                return self.serializer_class_read
            return self.serializer_class_write
        return super().get_serializer_class()

    def paginate_queryset(self, queryset):
        no_pagination = self.request.query_params.get('no_pagination', 'false').lower() == 'true'
        if no_pagination:
            return None
        return super().paginate_queryset(queryset)
    

class get_droit_et_acceer_aux_modules(APIView):
    async def get(self, request):
        
        id_profil = request.query_params.get('id_profil')
        code_societe = request.query_params.get('code_societe')
        fonction_id = request.query_params.get('fonction_id')
        
        if not id_profil or not code_societe or not fonction_id:
            return Response({"detail":"veuillez fournir  id_profil et code_societe"})
        
        qs = droit_access.objects.filter(profil_id=id_profil,code_societe=code_societe,fonction_id=fonction_id) \
            .select_related("module_id", "module_route_id",'fonction_id') \
            .values(
                'module_id__module_id',
                'module_id__module_descr',
                'module_id__icon',
                "module_route_id__path",
                "niveau_menu",
                "fonction_id",
                "fonction_id__description",
            ) \
            .distinct() \
            .order_by("niveau_menu")

        data = await sync_to_async(list)(qs)
        return Response(data, status=status.HTTP_200_OK)
    
class ModulesWithRoutesView(APIView):
    async def get(self, request):
        
        id_profil = request.query_params.get('id_profil')
        code_societe = request.query_params.get('code_societe')
        fonction_id = request.query_params.get('fonction_id')
        
        if not id_profil or not code_societe or not fonction_id:
            return Response({"detail":"veuillez fournir: id_profil , code_societe et fonction_id "})

        qs = droit_access.objects.filter(profil_id=id_profil,code_societe=code_societe,fonction_id=fonction_id).exclude(module_id__isnull=True).select_related("module_id", "module_route_id").order_by("niveau_menu")
        droit_list = await sync_to_async(list)(qs)

        module_data = {}

        for da in droit_list:
            module = da.module_id
            route = da.module_route_id

            if module.module_id not in module_data:
                module_data[module.module_id] = {
                    "module": module,
                    "routes": []
                }

            module_data[module.module_id]["routes"].append({
                "route": route,
                "create_flag": da.create_flag,
                "update_flag": da.update_flag,
                "delete_flag": da.delete_flag,
            })

        result = []

        for module_id, data in module_data.items():
            module = data["module"]
            routes = data["routes"]

            result.append({
                "module_descr": module.module_descr,
                "path": module.path,
                "icon": module.icon,
                "routes": [
                    {
                        "nom_route": r["route"].nom_route,
                        "path": r["route"].path,
                        "collect": r["route"].collect,
                        "create_flag": r["create_flag"],
                        "update_flag": r["update_flag"],
                        "delete_flag": r["delete_flag"],
                    }
                    for r in routes
                ]
            })
           
        return Response(result, status=status.HTTP_200_OK)
    

class ModulesWithRoutesView2(APIView):
    async def get(self, request):
        qs = module_route.objects.select_related("module_id").order_by("module_id")
        route_list = await sync_to_async(list)(qs)
        modules_map = {}

        for r in route_list:
            mod = r.module_id

            if mod.module_id not in modules_map:
                modules_map[mod.module_id] = {
                    "module_descr": mod.module_descr,
                    "path": mod.path,
                    "icon": mod.icon,
                    "routes": []
                }

            modules_map[mod.module_id]["routes"].append({
                "nom_route": r.nom_route,
                "path": r.path,
                "collect": r.collect
            })
            
        result = list(modules_map.values())

        return Response(result, status=status.HTTP_200_OK)

    