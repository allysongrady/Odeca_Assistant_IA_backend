<!-- INSTALLATION GLOBALE -->
python -m venv .venv
source .venv/bin/activate
pip install uv
uv sync
uv add django


pip install --upgrade uv

uvicorn audit_odecaBack.asgi:application --lifespan off --reload --port 8000
<!-- locust -f locustfile.py --host http://127.0.0.1:8000 -->
locust -f locustfile.py --host https://metebusiness.com:6780

https://pypi.org/project/drf-flex-fields/



https://apps.mediabox.bi:8030/audit_odeca/api/V2/swagger/
https://apps.mediabox.bi:8030/starlink/send_email_clients/?test=true
https://apps.mediabox.bi:8030/vision/statistiques_globales/




EXPAND:

class NonPayesListAPIView(APIView):
    class Pagination(PageNumberPagination):
        page_size = 20
        page_size_query_param = "page_size"
        max_page_size = 10000

    def get(self, request):
        echeance_id = request.GET.get("echeance_id")
        annee = request.GET.get("annee")

        filtres = Q()
        if echeance_id:
            filtres &= Q(echeance_id=echeance_id)
        if annee:
            filtres &= Q(date_insertion__year=annee)

        # IDs des kits payés
        kits_payes_ids = starlink_abonnement_paiement.objects.filter(
            filtres
        ).values_list("client_kit_abonnement_id", flat=True).distinct()

        non_payes_qs = StarlinkClientKitAbonnement.objects.exclude(
            id__in=kits_payes_ids
        ).select_related("type_abonnement", "type_kit", "client_id").order_by("id")

        paginator = self.Pagination()
        page = paginator.paginate_queryset(non_payes_qs, request)

        serializer = StarlinkClientKitAbonnementSerializer(
            page,
            many=True,
            context={"request": request}
        )

        return paginator.get_paginated_response(serializer.data)

