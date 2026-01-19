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
