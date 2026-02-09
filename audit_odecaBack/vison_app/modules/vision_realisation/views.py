from rest_framework.response import Response
from rest_framework import status
from django.db import transaction
import json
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
