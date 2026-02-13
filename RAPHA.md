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


1 .PARTIE COLLECTE DES DONNEES
j'ai 2 scripts :
    1 . pour scraper facebook:
        je veux que tu l'optimise

    2 . j'utilise tweepy pour recuperer les info de x

et je veux que tu insere toutes ces infos (de x et facebook) dans un seul model de base de donnee, comme l'api de x retourne les ids des publications (posts) tu n'a a les comparer de ce qui existe dans la base de donnee si le post ayant cet id existe tu n'insere pas sinon tu insere (c pour eviter les doublons) et pour facebook a toi de chercher la maniere de marquer ou identifier si cet post a deja ete enregistrer dans la base de donnee .

mais j'insiste sur l'optimisation de l'api de facebook,la rapidite

mais apres cette collecte tu va faire un model d'intelligence artificielle:

2 INTELLIGENCE ARTIFICIELLE
    qui analyse la veracite de ces information et etre capable de tirer la conclusion d'apres les analyse des donnees colleecter
    ici aussi j'insiste sur l'optimisation , la rapidite

3 TECHNOLOGIE UTILISEE
    pour le backend utilise fastapi , pour les autres technologies je te laisse decider c qui son performat ou optimale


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
