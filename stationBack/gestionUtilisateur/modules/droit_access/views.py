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
    'MODULE_ID',
    'MODULE_ROUTE_ID',
    'MODULE_ROUTE_ID__MODULE_ID',
    'profil_id',
    ]

    permit_list_expands = [
        'MODULE_ID',
        'MODULE_ROUTE_ID',
        'MODULE_ROUTE_ID.MODULE_ID',
        'PROFIL_ID',
    ]
    


class get_droit_et_acceer_aux_modules(APIView):
    async def get(self, request, id_profil):
        qs = droit_access.objects.filter(PROFIL_ID=id_profil) \
            .select_related("MODULE_ID", "MODULE_ROUTE_ID") \
            .values(
                'MODULE_ID__MODULE_ID',
                'MODULE_ID__MODULE_DESCR',
                'MODULE_ID__ICON',
                "MODULE_ROUTE_ID__PATH",
                "NIVEAU_MENU",
            ) \
            .distinct() \
            .order_by("NIVEAU_MENU")

        data = await sync_to_async(list)(qs)
        return Response(data, status=status.HTTP_200_OK)
    
class ModulesWithRoutesView(APIView):
    async def get(self, request, profil_id):
        poste_id = request.query_params.get('poste_id')
        qs = droit_access.objects.filter(PROFIL_ID=profil_id)

        if poste_id:
            qs = qs.filter(POSTE_ID=poste_id)

        qs = (
            qs.exclude(MODULE_ID__isnull=True)
              .select_related("MODULE_ID", "MODULE_ROUTE_ID")
              .order_by("NIVEAU_MENU")
        )

        droit_list = await sync_to_async(list)(qs)

        module_data = {}

        for da in droit_list:
            module = da.MODULE_ID
            route = da.MODULE_ROUTE_ID

            if module.MODULE_ID not in module_data:
                module_data[module.MODULE_ID] = {
                    "module": module,
                    "routes": []
                }

            module_data[module.MODULE_ID]["routes"].append({
                "route": route,
                "CREATE_FLAG": da.CREATE_FLAG,
                "UPDATE_FLAG": da.UPDATE_FLAG,
                "DELETE_FLAG": da.DELETE_FLAG,
            })

        result = []

        for module_id, data in module_data.items():
            module = data["module"]
            routes = data["routes"]

            result.append({
                "MODULE_DESCR": module.MODULE_DESCR,
                "PATH": module.PATH,
                "ICON": module.ICON,
                "ROUTES": [
                    {
                        "NOM_ROUTE": r["route"].NOM_ROUTE,
                        "PATH": r["route"].PATH,
                        "COLLECT": r["route"].COLLECT,
                        "CREATE_FLAG": r["CREATE_FLAG"],
                        "UPDATE_FLAG": r["UPDATE_FLAG"],
                        "DELETE_FLAG": r["DELETE_FLAG"],
                    }
                    for r in routes
                ]
            })

        return Response(result, status=status.HTTP_200_OK)


    
# class get_droit_et_acceer_aux_modules(APIView):
#     async def get(self, request, id_profil):
#         data=droit_access.objects.filter(PROFIL_ID=id_profil).select_related("MODULE_ID","MODULE_ROUTE_ID").values('MODULE_ID__MODULE_ID','MODULE_ID__MODULE_DESCR','MODULE_ID__ICON',"MODULE_ROUTE_ID__PATH","NIVEAU_MENU").distinct().order_by("NIVEAU_MENU")
#         return Response(data)


# class ModulesWithRoutesView(APIView):
#     def get(self, request, profil_id):
#         poste_id = request.query_params.get('poste_id', None)

#         droit_access_qs = droit_access.objects.filter(PROFIL_ID=profil_id)
#         if poste_id:
#             droit_access_qs = droit_access_qs.filter(POSTE_ID=poste_id)

#         droit_access_list = (
#             droit_access_qs
#             .exclude(MODULE_ID__isnull=True)
#             .select_related('MODULE_ID', 'MODULE_ROUTE_ID')
#             .order_by('NIVEAU_MENU')
#         )

#         module_data = {}
#         for da in droit_access_list:
#             module = da.MODULE_ID
#             route = da.MODULE_ROUTE_ID
             
#             if module.MODULE_ID not in module_data:
#                 module_data[module.MODULE_ID] = {'module': module, 'routes': []}
            
#             module_data[module.MODULE_ID]['routes'].append({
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
#                 'PATH': module.PATH,
#                 'ICON': module.ICON,
#                 'ROUTES': [
#                     {
#                         'NOM_ROUTE': r['route'].NOM_ROUTE,
#                         'PATH': r['route'].PATH,
#                         'COLLECT': r['route'].COLLECT,
#                         'CREATE_FLAG': r['CREATE_FLAG'],
#                         'UPDATE_FLAG': r['UPDATE_FLAG'],
#                         'DELETE_FLAG': r['DELETE_FLAG'],
#                     } for r in routes
#                 ]
#             }
#             result.append(module_dict)

#         return Response(result, status=status.HTTP_200_OK)

