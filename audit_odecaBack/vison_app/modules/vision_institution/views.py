from .models import vision_institution
from .serialisers import vision_institutionSerializers
from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend

from rest_framework.decorators import api_view
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from vison_app.modules.vision_valuer_cible.models import *
from vison_app.modules.vision_pilier.models import *
from vison_app.modules.vision_objectif.models import *
from vison_app.modules.vision_objectif_indicateur_effet.models import *
from vison_app.modules.vision_objectif_indicateur_effet.models import *

class vision_institutionAPIView(viewsets.ModelViewSet):
    queryset = vision_institution.objects.all().order_by('description')
    serializer_class=vision_institutionSerializers



@api_view(['GET'])
def get_vision_2040_2026(request):

    data = []

    institutions = vision_institution.objects.all().order_by('id')

    for inst_index, inst in enumerate(institutions, start=1):

        inst_data = {
            "numero": f"{inst_index:02d}",
            "institution": inst.description,
            "piliers": []
        }

        piliers = vision_pilier.objects.filter(
            id_institution=inst
        ).order_by('id')

        for pil_index, pil in enumerate(piliers, start=1):

            pil_data = {
                "numero": f"PILIER {pil_index}",
                "pilier": pil.description,
                "objectifs": []
            }

            objectifs = vision_objectif.objects.filter(
                id_pilier=pil
            ).order_by('id')

            for obj_index, obj in enumerate(objectifs, start=1):

                obj_data = {
                    "numero": f"OBJECTIF {obj_index}",
                    "objectif": obj.description,
                    "indicateurs_effet": []
                }

                indicateurs_effet = vision_objectif_indicateur_effet.objects.filter(
                    id_objectif=obj
                ).order_by('id')

                for ind_eff_index, ind_eff in enumerate(indicateurs_effet, start=1):

                    ind_eff_data = {
                        "numero": f"INDICATEUR {obj_index}.{ind_eff_index}",
                        "indicateur_effet": ind_eff.description,
                        "indicateurs_cibles": []
                    }

                    indicateurs_cibles = vision_indicateur_cible.objects.filter(
                        id_indicateur_effet=ind_eff
                    ).order_by('id')

                    for ind_cib_index, ind_cib in enumerate(indicateurs_cibles, start=1):

                        # Retrieving values with new schema
                        # Note: The mapping for id_variable_cible <-> Year is not yet defined in the code.
                        # We return None for now to avoid crashes.
                        valeurs_queryset = vision_valuer_cible.objects.filter(
                            id_indicateur_cible=ind_cib
                        )
                        
                        ind_cib_data = {
                            "numero": f"{obj_index}.{ind_eff_index}.{ind_cib_index}",
                            "indicateur_cible": ind_cib.description,
                            "valeurs_cible": {
                                "VALEUR_CIBLE_2031": None,
                                "VALEUR_CIBLE_2032": None,
                                "VALEUR_CIBLE_2033": None,
                                "VALEUR_CIBLE_2034": None,
                                "VALEUR_CIBLE_2035": None,
                                "VALEUR_CIBLE_2036": None,
                                "VALEUR_CIBLE_2037": None,
                                "VALEUR_CIBLE_2038": None,
                                "VALEUR_CIBLE_2039": None,
                                "VALEUR_CIBLE_2040": None,
                                "VALEUR_CIBLE_2050": None,
                                "VALEUR_CIBLE_2060": None,
                            }
                        }

                        ind_eff_data["indicateurs_cibles"].append(ind_cib_data)

                    obj_data["indicateurs_effet"].append(ind_eff_data)

                pil_data["objectifs"].append(obj_data)

            inst_data["piliers"].append(pil_data)

        data.append(inst_data)

    return Response({
        "status": True,
        "data": data
    })




import os
# import pandas as pd
from django.conf import settings
from django.db import transaction

@api_view(['GET'])
def insert_vision_2040_2026(request):
    return Response({"message": "Non config"}, status=201)
    try:
        # Chemin du fichier Excel déjà présent dans media/excel/
        media_path = os.path.join(settings.MEDIA_ROOT, "excel/vision_1.xlsx")

        if not os.path.exists(media_path):
            return Response({"error": "Le fichier Excel n'existe pas dans media/excel/vision.xlsx."},
                            status=400)

        try:
            # Lecture du fichier Excel
            df = pd.read_excel(media_path, header=0)
            print(df.iloc[0])  # première ligne de données
            print(df.iloc[1])  # deuxième ligne de données
            print(df.isna().sum())  # compte le nombre de valeurs vides par colonne
        except Exception as e:
            return Response({"error": f"Erreur lors de la lecture du fichier Excel: {str(e)}"},
                            status=400)
        print("============================================================================")
        print("*********************************************************",df.columns)
        print(df.shape)  # renvoie (nombre de lignes, nombre de colonnes)
        print("============================================================================")

        with transaction.atomic():
            for _, row in df.iterrows():
                # Institution
                institution, _ = vision_institution.objects.get_or_create(description=row.iloc[0])

                # Pilier
                pilier, _ = vision_pilier.objects.get_or_create(id_institution=institution, description=row.iloc[1])

                # Objectif
                objectif, _ = vision_objectif.objects.get_or_create(id_pilier=pilier, description=row.iloc[2])

                # Indicateur d'effet
                indicateur_effet, _ = vision_objectif_indicateur_effet.objects.get_or_create(
                    id_objectif=objectif,
                    description=row.iloc[3]
                )

                # Indicateur cible
                indicateur_cible, _ = vision_indicateur_cible.objects.get_or_create(
                    id_indicateur_effet=indicateur_effet,
                    description=row.iloc[4]
                )

                # Valeurs cibles
                # Valeurs cibles - INSERTION DISABLED DUE TO SCHEMA CHANGE
                # The new schema requires creating multiple vision_valuer_cible records (normalized),
                # one for each year (mapped to id_variable_cible).
                # We need the mapping of Year -> id_variable_cible to implement this.
                
                # valuer_cible = vision_valuer_cible(
                #     id_indicateur_cible=indicateur_cible,
                #     ...
                # )
                # valuer_cible.save()

        return Response({"message": "Données insérées avec succès"}, status=201)

    except Exception as e:
        return Response(
            {"error": str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )