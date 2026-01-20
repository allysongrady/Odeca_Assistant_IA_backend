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
    queryset = vision_institution.objects.all().order_by('DESCRIPTION')
    serializer_class=vision_institutionSerializers



@api_view(['GET'])
def get_vision_2040_2026(request):

    data = []

    institutions = vision_institution.objects.all().order_by('id')

    for inst_index, inst in enumerate(institutions, start=1):

        inst_data = {
            "numero": f"{inst_index:02d}",
            "institution": inst.DESCRIPTION,
            "piliers": []
        }

        piliers = vision_pilier.objects.filter(
            ID_INSTITUTION=inst
        ).order_by('id')

        for pil_index, pil in enumerate(piliers, start=1):

            pil_data = {
                "numero": f"PILIER {pil_index}",
                "pilier": pil.DESCRIPTION,
                "objectifs": []
            }

            objectifs = vision_objectif.objects.filter(
                ID_PILIER=pil
            ).order_by('id')

            for obj_index, obj in enumerate(objectifs, start=1):

                obj_data = {
                    "numero": f"OBJECTIF {obj_index}",
                    "objectif": obj.DESCRIPTION,
                    "indicateurs_effet": []
                }

                indicateurs_effet = vision_objectif_indicateur_effet.objects.filter(
                    ID_OBJECTIF=obj
                ).order_by('id')

                for ind_eff_index, ind_eff in enumerate(indicateurs_effet, start=1):

                    ind_eff_data = {
                        "numero": f"INDICATEUR {obj_index}.{ind_eff_index}",
                        "indicateur_effet": ind_eff.DESCRIPTION,
                        "indicateurs_cibles": []
                    }

                    indicateurs_cibles = vision_indicateur_cible.objects.filter(
                        ID_INDICATEUR_EFFET=ind_eff
                    ).order_by('id')

                    for ind_cib_index, ind_cib in enumerate(indicateurs_cibles, start=1):

                        valeurs = vision_valuer_cible.objects.filter(
                            ID_INDICATIF_CIBLE=ind_cib
                        ).first()

                        ind_cib_data = {
                            "numero": f"{obj_index}.{ind_eff_index}.{ind_cib_index}",
                            "indicateur_cible": ind_cib.DESCRIPTION,
                            "valeurs_cible": {
                                "VALEUR_CIBLE_2031": valeurs.VALEUR_CIBLE_2031 if valeurs else None,
                                "VALEUR_CIBLE_2032": valeurs.VALEUR_CIBLE_2032 if valeurs else None,
                                "VALEUR_CIBLE_2033": valeurs.VALEUR_CIBLE_2033 if valeurs else None,
                                "VALEUR_CIBLE_2034": valeurs.VALEUR_CIBLE_2034 if valeurs else None,
                                "VALEUR_CIBLE_2035": valeurs.VALEUR_CIBLE_2035 if valeurs else None,
                                "VALEUR_CIBLE_2036": valeurs.VALEUR_CIBLE_2036 if valeurs else None,
                                "VALEUR_CIBLE_2037": valeurs.VALEUR_CIBLE_2037 if valeurs else None,
                                "VALEUR_CIBLE_2038": valeurs.VALEUR_CIBLE_2038 if valeurs else None,
                                "VALEUR_CIBLE_2039": valeurs.VALEUR_CIBLE_2039 if valeurs else None,
                                "VALEUR_CIBLE_2040": valeurs.VALEUR_CIBLE_2040 if valeurs else None,
                                "VALEUR_CIBLE_2050": valeurs.VALEUR_CIBLE_2050 if valeurs else None,
                                "VALEUR_CIBLE_2060": valeurs.VALEUR_CIBLE_2060 if valeurs else None,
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
                institution, _ = vision_institution.objects.get_or_create(DESCRIPTION=row.iloc[0])

                # Pilier
                pilier, _ = vision_pilier.objects.get_or_create(ID_INSTITUTION=institution, DESCRIPTION=row.iloc[1])

                # Objectif
                objectif, _ = vision_objectif.objects.get_or_create(ID_PILIER=pilier, DESCRIPTION=row.iloc[2])

                # Indicateur d'effet
                indicateur_effet, _ = vision_objectif_indicateur_effet.objects.get_or_create(
                    ID_OBJECTIF=objectif,
                    DESCRIPTION=row.iloc[3]
                )

                # Indicateur cible
                indicateur_cible, _ = vision_indicateur_cible.objects.get_or_create(
                    ID_INDICATEUR_EFFET=indicateur_effet,
                    DESCRIPTION=row.iloc[4]
                )

                # Valeurs cibles
                valuer_cible = vision_valuer_cible(
                    ID_INDICATIF_CIBLE=indicateur_cible,
                    VALEUR_CIBLE_2031=row.iloc[5],
                    VALEUR_CIBLE_2032=row.iloc[6],
                    VALEUR_CIBLE_2033=row.iloc[7],
                    VALEUR_CIBLE_2034=row.iloc[8],
                    VALEUR_CIBLE_2035=row.iloc[9],
                    VALEUR_CIBLE_2036=row.iloc[10],
                    VALEUR_CIBLE_2037=row.iloc[11],
                    VALEUR_CIBLE_2038=row.iloc[12],
                    VALEUR_CIBLE_2039=row.iloc[13],
                    VALEUR_CIBLE_2040=row.iloc[14],
                    VALEUR_CIBLE_2050=row.iloc[15],
                    VALEUR_CIBLE_2060=row.iloc[16],  # indice 16 correct
                )
                valuer_cible.save()

        return Response({"message": "Données insérées avec succès"}, status=201)

    except Exception as e:
        return Response(
            {"error": str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )