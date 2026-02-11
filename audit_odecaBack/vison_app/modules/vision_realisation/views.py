from rest_framework.response import Response
from rest_framework import status
from django.db import connection, transaction
import json

from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Count, Sum, Avg

from vison_app.modules.vision_realisation_statut.models import vision_realisation_statut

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

from vison_app.modules.vision_institution.models import vision_institution
from vison_app.modules.vision_pilier.models import vision_pilier
from vison_app.modules.vision_objectif.models import vision_objectif
from vison_app.modules.vision_indicateur_cible.models import vision_indicateur_cible
from vison_app.modules.vision_valuer_cible.models import vision_valuer_cible
from vison_app.modules.vision_glob_indicateur_effet.models import vision_glob_indicateur_effet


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
        statuts = (
            vision_realisation_statut.objects
            .annotate(total=Count("realisations"))
            .values("description", "niveau", "total")
        )

        stats = {}

        for s in statuts:
            if s["niveau"]:
                key = f'{s["description"]}_{s["niveau"]}'
            else:
                key = s["description"]

            key = key.replace(" ", "_").upper()
            stats[key] = s["total"]

        return Response(stats)
    
# class vision_statut_globalAPIView(APIView):
#     def get(self, request):
        
#         stats={
#             "vision_institution":vision_institution.objects.count(),
#             "vision_pilier":vision_pilier.objects.count(),
#             "vision_objectif":vision_objectif.objects.count(),
#             "vision_indicateur_cible":vision_indicateur_cible.objects.count(),
#             "vision_valeur_cible":vision_valuer_cible.objects.count(),  
#             "vision_glob_indicateur_effet":vision_glob_indicateur_effet.objects.count(),  
#         }
        
#         return Response(stats)
    
class vision_statut_globalAPIView(APIView):
    
    def get(self, request):
        query = """
        SELECT
          (SELECT COUNT(*) FROM vision.vision_institution)           AS vision_institution,
          (SELECT COUNT(*) FROM vision.vision_pilier)                AS vision_pilier,
          (SELECT COUNT(*) FROM vision.vision_objectif)              AS vision_objectif,
          (SELECT COUNT(*) FROM vision.vision_indicateur_cible)      AS vision_indicateur_cible,
          (SELECT COUNT(*) FROM vision.vision_valuer_cible)          AS vision_valeur_cible,
          (SELECT COUNT(*) FROM vision.vision_glob_indicateur_effet) AS vision_glob_indicateur_effet
        """

        with connection.cursor() as cursor:
            cursor.execute(query)
            row = cursor.fetchone()

        stats = {
            "vision_institution": row[0],
            "vision_pilier": row[1],
            "vision_objectif": row[2],
            "vision_indicateur_cible": row[3],
            "vision_valeur_cible": row[4],
            "vision_glob_indicateur_effet": row[5],
        }

        return Response(stats)