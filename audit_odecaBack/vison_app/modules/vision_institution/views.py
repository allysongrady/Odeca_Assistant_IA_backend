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



# import pandas as pd
# from django.db import transaction

# @api_view(['POST'])
# def insert_vision_2040_2026(request):

#     if 'file' not in request.FILES:
#         return Response(
#             {"error": "Aucun fichier envoyé"},
#             status=400
#         )

#     file = request.FILES['file']

#     try:
#         df = pd.read_excel(file)
#     except Exception as e:
#         return Response(
#             {"error": f"Erreur lecture Excel : {str(e)}"},
#             status=400
#         )

#     try:
#         with transaction.atomic():

#             for _, row in df.iterrows():

#                 inst, _ = vision_institution.objects.get_or_create(
#                     DESCRIPTION=row['INSTITUTIONS']
#                 )

#                 pil, _ = vision_pilier.objects.get_or_create(
#                     ID_INSTITUTION=inst,
#                     DESCRIPTION=row['PILIER']
#                 )

#                 obj, _ = vision_objectif.objects.get_or_create(
#                     ID_PILIER=pil,
#                     DESCRIPTION=row['OBJECTIF']
#                 )

#                 ind_eff, _ = vision_objectif_indicateur_effet.objects.get_or_create(
#                     ID_OBJECTIF=obj,
#                     DESCRIPTION=row["OBJECTIFS ET INDICATEUR D'EFFET"]
#                 )

#                 ind_cib, _ = vision_indicateur_cible.objects.get_or_create(
#                     ID_INDICATEUR_EFFET=ind_eff,
#                     DESCRIPTION=row["INDICATEUR ET CIBLES POUR LA VISION"]
#                 )

#                 vision_valuer_cible.objects.update_or_create(
#                     ID_INDICATIF_CIBLE=ind_cib,
#                     defaults={
#                         "VALEUR_CIBLE_2031": row.get("VALEUR CIBLE 2031"),
#                         "VALEUR_CIBLE_2032": row.get("VALEUR CIBLE 2032"),
#                         "VALEUR_CIBLE_2033": row.get("VALEUR CIBLE 2033"),
#                         "VALEUR_CIBLE_2034": row.get("VALEUR CIBLE 2034"),
#                         "VALEUR_CIBLE_2035": row.get("VALEUR CIBLE 2035"),
#                         "VALEUR_CIBLE_2036": row.get("VALEUR CIBLE 2036"),
#                         "VALEUR_CIBLE_2037": row.get("VALEUR CIBLE 2037"),
#                         "VALEUR_CIBLE_2038": row.get("VALEUR CIBLE 2038"),
#                         "VALEUR_CIBLE_2039": row.get("VALEUR CIBLE 2039"),
#                         "VALEUR_CIBLE_2040": row.get("VALEUR CIBLE 2040"),
#                         "VALEUR_CIBLE_2050": row.get("VALEUR CIBLE 2050"),
#                         "VALEUR_CIBLE_2060": row.get("VALEUR CIBLE 2060"),
#                     }
#                 )

#         return Response({
#             "status": True,
#             "message": "Import terminé avec succès"
#         })

#     except Exception as e:
#         return Response(
#             {"error": str(e)},
#             status=500
#         )

# def insert_vision_2040_2026(request):
    # Vérifiez si le fichier a été fourni dans la requête
    if 'FICHIER_EXCEL' not in request.FILES:
        return Response({"error": "Aucun fichier Excel fourni."}, status=status.HTTP_400_BAD_REQUEST)

    try:
        # Lecture du fichier Excel
        df = pd.read_excel(request.FILES['FICHIER_EXCEL'])
    except Exception as e:
        return Response({"error": f"Erreur lors de la lecture du fichier Excel: {str(e)}"}, status=status.HTTP_400_BAD_REQUEST)
    
    with transaction.atomic():
        for index, row in df.iterrows():
            # Insérer ou obtenir l'institution
            institution_desc = row['INSTITUTION']
            institution, created = vision_institution.objects.get_or_create(DESCRIPTION=institution_desc)

            # Insérer ou obtenir le pilier
            pilier_desc = row['PILIER']
            pilier, created = vision_pilier.objects.get_or_create(ID_INSTITUTION=institution, DESCRIPTION=pilier_desc)

            # Insérer ou obtenir l'objectif
            objectif_desc = row['OBJECTIF']
            objectif, created = vision_objectif.objects.get_or_create(ID_PILIER=pilier, DESCRIPTION=objectif_desc)

            # Insérer ou obtenir l'indicateur d'effet
            indicateur_effet_desc = row['OBJECTIFS ET INDICATEUR  D\'EFFET']
            indicateur_effet, created = vision_objectif_indicateur_effet.objects.get_or_create(
                ID_OBJECTIF=objectif, DESCRIPTION=indicateur_effet_desc
            )

            # Insérer ou obtenir l'indicateur cible
            indicateur_cible_desc = row['INDICATEUR ET CIBLES POUR  LA VISION 2040-2060']
            indicateur_cible, created = vision_indicateur_cible.objects.get_or_create(
                ID_INDICATEUR_EFFET=indicateur_effet, DESCRIPTION=indicateur_cible_desc
            )

            # Insérer les valeurs cibles
            valuer_cible = vision_valuer_cible(
                ID_INDICATIF_CIBLE=indicateur_cible,
                VALEUR_CIBLE_2031=row.get('VALEUR_CIBLE_2031'),
                VALEUR_CIBLE_2032=row.get('VALEUR_CIBLE_2032'),
                VALEUR_CIBLE_2033=row.get('VALEUR_CIBLE_2033'),
                VALEUR_CIBLE_2034=row.get('VALEUR_CIBLE_2034'),
                VALEUR_CIBLE_2035=row.get('VALEUR_CIBLE_2035'),
                VALEUR_CIBLE_2036=row.get('VALEUR_CIBLE_2036'),
                VALEUR_CIBLE_2037=row.get('VALEUR_CIBLE_2037'),
                VALEUR_CIBLE_2038=row.get('VALEUR_CIBLE_2038'),
                VALEUR_CIBLE_2039=row.get('VALEUR_CIBLE_2039'),
                VALEUR_CIBLE_2040=row.get('VALEUR_CIBLE_2040'),
                VALEUR_CIBLE_2050=row.get('VALEUR_CIBLE_2050'),
                VALEUR_CIBLE_2060=row.get('VALEUR_CIBLE_2060'),
            )
            valuer_cible.save()

    return Response({"message": "Données insérées avec succès"}, status=status.HTTP_201_CREATED)