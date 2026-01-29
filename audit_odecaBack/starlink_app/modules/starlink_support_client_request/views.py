from .serialisers import J_starlink_support_client_requestSerializer,I_starlink_support_client_requestSerializer
from cafe_app.utils import CustomPagination
from .models import starlink_support_client_request
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filters import starlink_support_client_requestFilter
from django.db import transaction
from rest_framework.response import Response
from rest_framework import status
from gestionUtilisateur.utils import DynamicExpandMixin

class starlink_support_client_requestAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = starlink_support_client_request.objects.all().order_by('-date_insertion')
    serializer_class_read = J_starlink_support_client_requestSerializer
    serializer_class_write = I_starlink_support_client_requestSerializer
    filterset_class = starlink_support_client_requestFilter
    permit_list_expands = ["appel_canal_id", "client_id","client_id.type_client","user_id","user_id.profil_id","user_id.fonction_id"]
    pagination_class=CustomPagination
    
    @transaction.atomic
    def create(self, request, *args, **kwargs):

        data = request.data.copy()
        support_details = data.pop("support_details", [])
        
        serializer = self.get_serializer(data=data)
        serializer.is_valid(raise_exception=True)
        support_request = serializer.save(user_id=request.user)
        serializer = self.serializer_class_write(data=data)
        serializer.is_valid(raise_exception=True)
        support_request = serializer.save()

        from starlink_app.modules.starlink_support_sujet_demande.models import starlink_support_sujet_demande
        from starlink_app.modules.starlink_support_client_request_detail.models import starlink_support_client_request_detail
        for detail in support_details:
            sujet_id = detail.get("sujet_demande_id")

            if not sujet_id:
                sujet = starlink_support_sujet_demande.objects.create(description=detail.get("autre_sujet_demande"))
            else:
                sujet = starlink_support_sujet_demande.objects.get(id=sujet_id)

            starlink_support_client_request_detail.objects.create(
                support_request_id=support_request,
                sujet_demande_id=sujet,
                description=detail.get("description") or None,
                action=detail.get("action") or None,
            )

        return Response({"message": "Support request created successfully"},status=status.HTTP_201_CREATED)
