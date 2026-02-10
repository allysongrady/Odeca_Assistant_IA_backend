from rest_framework.response import Response
from rest_framework import status
from django.db import transaction
import json

from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Count, Sum, Avg

from .filter import vision_realisationFilter
from .serialisers import (
    J_vision_realisationSerializers,
    I_vision_realisationSerializers,
)
from .models import vision_realisation
from vison_app.modules.vision_realisation_activite.models import (
    vision_realisation_activite,
)
from vison_app.modules.vision_realisation_preuve.models import vision_realisation_preuve
from gestionUtilisateur.utils import DynamicExpandMixin
from rest_flex_fields.views import FlexFieldsModelViewSet


class vision_realisationAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):

    queryset = vision_realisation.objects.all().order_by("-id")
    serializer_class_read = J_vision_realisationSerializers
    serializer_class_write = I_vision_realisationSerializers
    filterset_class = vision_realisationFilter

    permit_list_expands = [
        "valeur_cible_id",
        "valeur_cible_id.id_indicateur_cible",
        "valeur_cible_id.id_indicateur_cible.id_indicateur_effet",
        "valeur_cible_id.id_indicateur_cible.id_indicateur_effet.id_objectif",
        "valeur_cible_id.id_indicateur_cible.id_indicateur_effet.id_objectif.id_pilier",
        "valeur_cible_id.id_indicateur_cible.id_indicateur_effet.id_objectif.id_pilier.id_institution",
        "valeur_cible_id.id_indicateur_cible.frequence_id",
        "valeur_cible_id.id_indicateur_cible.responsable_id",
        "valeur_cible_id.id_variable_cible",
        "valeur_cible_id.id_indicateur_cible.id_indicateur_cible",
        "valeur_cible_id.id_indicateur_cible.id_indicateur_effet.id_indicateur_effet",
        "valeur_cible_id.id_indicateur_cible.id_indicateur_effet.id_objectif.id_objectif",
        "valeur_cible_id.id_indicateur_cible.id_indicateur_effet.id_objectif.id_pilier.id_pilier",
        "user_id",
        "user_id.profil_id",
        "user_id.fonction_id",
        "statut_id",
    ]


    # --------------------------------------------------
    # CREATE
    # --------------------------------------------------
    @transaction.atomic
    def create(self, request, *args, **kwargs):

        data = request.data

        # 1️⃣ CREATION REALISATION
        serializer = self.serializer_class_write(data=data)
        serializer.is_valid(raise_exception=True)

        realisation = serializer.save()

        # --------------------------------------------------
        # 2️⃣ ACTIVITES
        # --------------------------------------------------
        activities_raw = data.get("activities")

        if activities_raw:
            activities = json.loads(activities_raw)

            activites_bulk = [
                vision_realisation_activite(
                    realisation_id=realisation,
                    description=act.get("description"),
                    date_debut=act.get("date_debut"),
                    date_fin=act.get("date_fin"),
                )
                for act in activities
            ]

            vision_realisation_activite.objects.bulk_create(activites_bulk)

        # --------------------------------------------------
        # 3️⃣ PREUVES
        # --------------------------------------------------
        preuves_raw = data.get("preuves")

        if preuves_raw:
            preuves = json.loads(preuves_raw)

            preuves_objects = []

            for preuve in preuves:

                file_index = preuve.get("file_index")
                file_obj = None

                # récupération fichier selon index
                if file_index is not None:
                    file_key = f"preuve_file_{file_index}"
                    file_obj = request.FILES.get(file_key)

                preuves_objects.append(
                    vision_realisation_preuve(
                        realisation_id=realisation,
                        description=preuve.get("description"),
                        path=file_obj,
                    )
                )

            vision_realisation_preuve.objects.bulk_create(preuves_objects)

        # --------------------------------------------------
        # 4️⃣ RESPONSE
        # --------------------------------------------------
        return Response(
            self.serializer_class_read(realisation).data, status=status.HTTP_201_CREATED
        )



class RealisationStatParStatutAPIView(APIView):
    def get(self, request):
        stats = {}
        from vison_app.modules.vision_realisation_statut.models import vision_realisation_statut

        for statut in vision_realisation_statut.objects.all():
            count = vision_realisation.objects.filter(statut_id=statut).count()

            if statut.niveau:
                key = f"{statut.description}_{statut.niveau}"
            else:
                key = statut.description

            key = key.replace(" ", "_").upper()

            stats[key] = count

        return Response(stats)

# class RealisationStatParStatutAPIView(APIView):
#     """
#     API qui retourne les statistiques des réalisations par statut.
    
#     Optionnel : 
#         - ?start_date=YYYY-MM-DD
#         - ?end_date=YYYY-MM-DD
#         - ?user_id=1
#     """

#     def get(self, request):
#         queryset = vision_realisation.objects.all()

#         # Filtre par date si fourni
#         start_date = request.query_params.get('start_date')
#         end_date = request.query_params.get('end_date')
#         if start_date:
#             queryset = queryset.filter(date_insertion__gte=start_date)
#         if end_date:
#             queryset = queryset.filter(date_insertion__lte=end_date)

#         # Filtre par utilisateur si fourni
#         user_id = request.query_params.get('user_id')
#         if user_id:
#             queryset = queryset.filter(user_id=user_id)

#         # Agrégation par statut
#         stats = queryset.values(
#             'statut_id__id', 
#             'statut_id__name'
#         ).annotate(
#             total_realisations=Count('id'),
#             somme_valeurs=Sum('valeur_realisation'),
#             moyenne_valeurs=Avg('valeur_realisation')
#         ).order_by('statut_id__id')

#         return Response(list(stats))
