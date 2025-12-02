from adrf.views import APIView
from .models import droit_access
from rest_framework import status
from mixin import DynamicExpandMixin
from asgiref.sync import sync_to_async
from rest_framework.response import Response
from rest_flex_fields.views import FlexFieldsModelViewSet
from django_filters.rest_framework import DjangoFilterBackend as FB
from .serialisers import I_droit_accessSerializers,J_droit_accessSerializers
class droit_accessAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = droit_access.objects.all().order_by()
    serializer_class_read=J_droit_accessSerializers
    serializer_class_write=I_droit_accessSerializers
    filter_backends =[FB]
    
    filterset_fields = [
    'module_id',
    'module_route_id',
    'module_route_id__module_id',
    'profil_id',
    ]

    permit_list_expands = [
        'module_id',
        'module_route_id',
        'module_route_id.module_id',
        'profil_id',
    ]
    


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
            return Response({"detail":"veuillez fournir  id_profil et code_societe fonction_id"})

        qs = droit_access.objects.filter(profil_id=id_profil,code_societe=code_societe,fonction_id=fonction_id)

        qs = (
            qs.exclude(module_id__isnull=True)
              .select_related("module_id", "module_route_id")
              .order_by("niveau_menu")
        )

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


    
# class get_droit_et_acceer_aux_modules(APIView):
#     async def get(self, request, id_profil):
#         data=droit_access.objects.filter(profil_id=id_profil).select_related("module_id","module_route_id").values('module_id__module_id','MODULE_ID__MODULE_DESCR','MODULE_ID__ICON',"MODULE_ROUTE_ID__PATH","NIVEAU_MENU").distinct().order_by("NIVEAU_MENU")
#         return Response(data)


# class ModulesWithRoutesView(APIView):
#     def get(self, request, profil_id):
#         poste_id = request.query_params.get('poste_id', None)

#         droit_access_qs = droit_access.objects.filter(profil_id=profil_id)
#         if poste_id:
#             droit_access_qs = droit_access_qs.filter(POSTE_ID=poste_id)

#         droit_access_list = (
#             droit_access_qs
#             .exclude(MODULE_ID__isnull=True)
#             .select_related('module_id', 'module_route_id')
#             .order_by('NIVEAU_MENU')
#         )

#         module_data = {}
#         for da in droit_access_list:
#             module = da.module_id
#             route = da.module_route_id
             
#             if module.module_id not in module_data:
#                 module_data[module.module_id] = {'module': module, 'routes': []}
            
#             module_data[module.module_id]['routes'].append({
#                 'route': route,
#                 'CREATE_FLAG': da.CREATE_FLAG,
#                 'UPDATE_FLAG': da.UPDATE_FLAG,
#                 'DELETE_FLAG': da.DELETE_FLAG,
#             })
        
#         result = []
#         for module_id in module_data:
#             module = module_data[module_id]['module']
#             routes = module_data[module_id]['routes']
            
#             module_dict = {
#                 'MODULE_DESCR': module.MODULE_DESCR,
#                 'path': module.path,
#                 'ICON': module.ICON,
#                 'ROUTES': [
#                     {
#                         'nom_route': r['route'].nom_route,
#                         'path': r['route'].path,
#                         'collect': r['route'].collect,
#                         'CREATE_FLAG': r['CREATE_FLAG'],
#                         'UPDATE_FLAG': r['UPDATE_FLAG'],
#                         'DELETE_FLAG': r['DELETE_FLAG'],
#                     } for r in routes
#                 ]
#             }
#             result.append(module_dict)

#         return Response(result, status=status.HTTP_200_OK)

