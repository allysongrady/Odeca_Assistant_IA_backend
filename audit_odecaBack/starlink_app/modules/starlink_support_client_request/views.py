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
    filterset_fields = ['client_id','client_id__type_client','client_id__nature_client_id','appel_canal_id','user_id','user_id__profil_id','user_id__fonction_id','canal_connaissance_id']
    permit_list_expands = ['client_id','client_id.type_client','canal_connaissance_id','client_id.nature_client_id','appel_canal_id','user_id','user_id.profil_id','user_id.fonction_id','statut',]
    search_fields = ['client_id__nom','client_id__type_client__description','client_id__telephone','client_id__email','client_id__code','client_id__personne_contact','client_id__nature_client_id__description','client_id__nif','client_id__code_new','appel_canal_id__description','user_id__log_in','user_id__password','user_id__prenom','user_id__telephone','user_id__email_pro','user_id__profil_id__profil_descr','user_id__profil_id__code_societe','user_id__fonction_id__description','user_id__fonction_id__code_societe','user_id__code_societe','user_id__color',]
    pagination_class=CustomPagination
    
    @transaction.atomic
    def create(self, request, *args, **kwargs):
        data = request.data.copy()
        support_details = data.pop("support_details", [])
    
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
                action_id_id=detail.get("action_id") or None,
            )

        return Response({"message": "Support request created successfully"},status=status.HTTP_201_CREATED)
    
    @transaction.atomic
    def partial_update(self, request, *args, **kwargs):
        instance = self.get_object()
        data = request.data.copy()
        support_details = data.pop("support_details", None)

        serializer = self.serializer_class_write(instance, data=data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        if support_details is not None:
            from starlink_app.modules.starlink_support_sujet_demande.models import starlink_support_sujet_demande
            from starlink_app.modules.starlink_support_client_request_detail.models import starlink_support_client_request_detail

            existing_ids = []

            for detail in support_details:
                detail_id = detail.get("id")
                sujet_id = detail.get("sujet_demande_id")

                if not sujet_id:
                    sujet = starlink_support_sujet_demande.objects.create(
                        description=detail.get("autre_sujet_demande")
                    )
                else:
                    sujet = starlink_support_sujet_demande.objects.get(id=sujet_id)

                if detail_id:
                    detail_obj = starlink_support_client_request_detail.objects.get(
                        id=detail_id,
                        support_request_id=instance
                    )
                    detail_obj.sujet_demande_id = sujet
                    detail_obj.description = detail.get("description") or None
                    detail_obj.action_id_id = detail.get("action_id") or None
                    detail_obj.save()
                    existing_ids.append(detail_id)
                else:
                    new_detail = starlink_support_client_request_detail.objects.create(
                        support_request_id=instance,
                        sujet_demande_id=sujet,
                        description=detail.get("description") or None,
                        action_id_id=detail.get("action_id") or None,
                    )
                    existing_ids.append(new_detail.id)

            starlink_support_client_request_detail.objects.filter(
                support_request_id=instance
            ).exclude(id__in=existing_ids).delete()

        return Response(
            {"message": "Support request updated successfully"},
            status=status.HTTP_200_OK)
        
    @transaction.atomic
    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        from starlink_app.modules.starlink_support_client_request_detail.models import starlink_support_client_request_detail
        starlink_support_client_request_detail.objects.filter(
            support_request_id=instance
        ).delete()
        
        instance.delete()

        return Response(
            {"message": "Support request and its details deleted successfully"},
            status=status.HTTP_204_NO_CONTENT
        )