from .serialisers import droit_accessSerializers,jointuredroit_accessSerializers
from .models import droit_access
from rest_framework import viewsets
from rest_framework.views import APIView
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_framework.response import Response
from rest_framework import status


class droit_accessAPIView(viewsets.ModelViewSet):
    queryset = droit_access.objects.all().order_by()
    serializer_class_read=jointuredroit_accessSerializers
    serializer_class_write=droit_accessSerializers
    filter_backends =[FB]
    filterset_fields = ["MODULE_ROUTE_ID","MODULE_ID","PROFIL_ID"]
    
    def get_serializer_class(self):
        if self.request.method in ['GET', 'HEAD']:
             return self.serializer_class_read
        return self.serializer_class_write
    
class get_droit_et_acceer_aux_modules(APIView):
    def get(self, request, id_profil):
        data=droit_access.objects.filter(PROFIL_ID=id_profil).select_related("MODULE_ID","MODULE_ROUTE_ID").values('MODULE_ID__MODULE_ID','MODULE_ID__MODULE_DESCR','MODULE_ID__ICON',"MODULE_ROUTE_ID__PATH","NIVEAU_MENU").distinct().order_by("NIVEAU_MENU")
        return Response(data)


class ModulesWithRoutesView(APIView):
    def get(self, request, profil_id):
        poste_id = request.query_params.get('poste_id', None)

        droit_access_qs = droit_access.objects.filter(PROFIL_ID=profil_id)
        if poste_id:
            droit_access_qs = droit_access_qs.filter(POSTE_ID=poste_id)

        droit_access_list = (
            droit_access_qs
            .exclude(MODULE_ID__isnull=True)
            .select_related('MODULE_ID', 'MODULE_ROUTE_ID')
            .order_by('NIVEAU_MENU')
        )

        module_data = {}
        for da in droit_access_list:
            module = da.MODULE_ID
            route = da.MODULE_ROUTE_ID
             
            if module.MODULE_ID not in module_data:
                module_data[module.MODULE_ID] = {'module': module, 'routes': []}
            
            module_data[module.MODULE_ID]['routes'].append({
                'route': route,
                'CREATE_FLAG': da.CREATE_FLAG,
                'UPDATE_FLAG': da.UPDATE_FLAG,
                'DELETE_FLAG': da.DELETE_FLAG,
            })
        
        result = []
        for module_id in module_data:
            module = module_data[module_id]['module']
            routes = module_data[module_id]['routes']
            
            module_dict = {
                'MODULE_DESCR': module.MODULE_DESCR,
                'PATH': module.PATH,
                'ICON': module.ICON,
                'ROUTES': [
                    {
                        'NOM_ROUTE': r['route'].NOM_ROUTE,
                        'PATH': r['route'].PATH,
                        'COLLECT': r['route'].COLLECT,
                        'CREATE_FLAG': r['CREATE_FLAG'],
                        'UPDATE_FLAG': r['UPDATE_FLAG'],
                        'DELETE_FLAG': r['DELETE_FLAG'],
                    } for r in routes
                ]
            }
            result.append(module_dict)

        return Response(result, status=status.HTTP_200_OK)

