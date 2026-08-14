
# import time
# import requests
# import openpyxl
# from openpyxl.utils import get_column_letter
# from django.http import HttpResponse
# from django.conf import settings
# from django.utils import timezone
# from rest_framework.decorators import action



from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination
from .models import StarlinkClientKitAbonnement
from .serialisers import StarlinkClientKitAbonnementSerializer, InsertStarlinkClientKitAbonnementSerializer
from .filters import StarlinkClientKitAbonnementFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from gestionUtilisateur.utils import DynamicExpandMixin


STARLINK_USAGE_URL = "https://apps.mediabox.bi:8030/starlink/usage/"
STARLINK_ACC_MBX = "ACC-5232391-32644-9"

class StarlinkClientKitAbonnementAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkClientKitAbonnement.objects.all().order_by('id')
    serializer_class = StarlinkClientKitAbonnementSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = StarlinkClientKitAbonnementFilter
    pagination_class = CustomPagination
    search_fields = ['code_client','service_line','site','type_kit__nom','type_kit__image','type_abonnement__description','client_id__nom','client_id__type_client__description','client_id__telephone','client_id__email','client_id__code','gestionnaire_id__description','kit_number','device_id']
    ordering_fields = ['id', 'date_insertion', 'statut']
    permit_list_expands = [
        'type_kit',
        'type_abonnement',
        'client_id',
        'client_id.type_client',
        'gestionnaire_id',
        'gestionnaire_id.user_id',
        'gestionnaire_id.user_id.profil_id',
    ]
    
    def get_serializer_class(self):
        if self.request.method in ['POST', 'PUT', 'PATCH']:
            return InsertStarlinkClientKitAbonnementSerializer
        return StarlinkClientKitAbonnementSerializer


    
    # # ------------------------------------------------------------------
    # # EXPORT EXCEL : DB + API usage Starlink (total consommé + recharge)
    # # ------------------------------------------------------------------
    # @action(detail=False, methods=['get'], url_path='export-quotas')
    # def export_quotas(self, request):
    #     kits = (
    #         StarlinkClientKitAbonnement.objects
    #         .select_related('client_id', 'type_kit', 'type_abonnement')
    #         .filter(client_id__nature_client_id=1)
    #         .order_by('id')
    #     )

    #     wb = openpyxl.Workbook()
    #     ws = wb.active
    #     ws.title = "Export Quotas"

    #     headers = [
    #         "CODE_CLIENT", "CLIENT_RAISON_SOCIALE", "KIT_NAME", "SERVICE_LINE",
    #         "Kit Origin", "KIT_TYPE", "SITE", "KIT_NUMBER", "STARLINK_ID",
    #         "Date acquisition", "DATE_1ER_ABO", "ANCIENNETE_MOIS", "PLAN_INITIAL",
    #         "TOTAL_CONSOMME", "RECHARGE_TP", "STATUS_CONSOLIDE",
    #     ]
    #     ws.append(headers)

    #     now = timezone.now()

    #     for kit in kits:
    #         client = kit.client_id
    #         date_insertion = kit.date_insertion
    #         anciennete_mois = None
    #         if date_insertion:
    #             anciennete_mois = (now.year - date_insertion.year) * 12 + (now.month - date_insertion.month)

    #         total_consomme = None
    #         recharge_tp = None

    #         if kit.service_line:
    #             for attempt in range(3):
    #                 try:
    #                     r = requests.get(
    #                         STARLINK_USAGE_URL,
    #                         params={"acc": STARLINK_ACC_MBX, "sl": kit.service_line},
    #                         timeout=15,
    #                     )
    #                     if r.status_code == 429:
    #                         time.sleep(1.5 * (attempt + 1))
    #                         continue
    #                     r.raise_for_status()
    #                     data = r.json()

    #                     results = data.get("content", {}).get("results", [])
    #                     if results:
    #                         service_plan = results[0].get("servicePlan", {}) or {}
    #                         data_blocks = (
    #                             service_plan.get("dataPoolUsage", {}) or {}
    #                         ).get("dataBlocks", []) or []

    #                         if data_blocks:
    #                             total_consomme = data_blocks[0].get("consumedAmountGB")

    #                         # "Recharge" = consommation Standard (hors quota) du cycle en cours
    #                         billing_cycles = results[0].get("billingCycles", []) or []
    #                         if billing_cycles:
    #                             recharge_tp = billing_cycles[-1].get("totalStandardGB")
    #                     break
    #                 except requests.RequestException:
    #                     time.sleep(1 * (attempt + 1))
    #                     continue

    #         ws.append([
    #             client.code_new if client else None,
    #             client.nom if client else None,
    #             kit.site,
    #             kit.service_line,
    #             "MBX",
    #             kit.type_kit.nom if kit.type_kit else None,
    #             kit.site,
    #             kit.kit_number,
    #             kit.device_id,
    #             date_insertion.strftime("%Y-%m-%d") if date_insertion else None,
    #             date_insertion.strftime("%Y-%m-%d") if date_insertion else None,
    #             anciennete_mois,
    #             kit.type_abonnement.description if kit.type_abonnement else None,
    #             total_consomme,
    #             recharge_tp,
    #             "ACTIF" if kit.statut == 1 else "INACTIF",
    #         ])

    #     for i, h in enumerate(headers, 1):
    #         ws.column_dimensions[get_column_letter(i)].width = max(15, len(h) + 2)

    #     response = HttpResponse(
    #         content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    #     )
    #     response['Content-Disposition'] = 'attachment; filename="export_quotas.xlsx"'
    #     wb.save(response)
    #     return response