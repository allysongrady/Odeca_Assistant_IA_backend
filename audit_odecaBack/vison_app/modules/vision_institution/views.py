from .models import vision_institution
from .serialisers import I_vision_institutionSerializers, vision_institutionSerializers
from .filter import vision_institutionFilter
from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from gestionUtilisateur.utils import DynamicExpandMixin
from rest_flex_fields.views import FlexFieldsModelViewSet

from rest_framework.decorators import api_view
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from vison_app.modules.vision_valuer_cible.models import *
from vison_app.modules.vision_pilier.models import *
from vison_app.modules.vision_objectif.models import *
from vison_app.modules.vision_objectif_indicateur_effet.models import *
from vison_app.modules.vision_variable_cible.models import *
from gestionUtilisateur.modules.admin_user.serialisers import I_AdminUserSerializer2
from django.contrib.auth.hashers import make_password
from datetime import datetime
from django.db import transaction
import os
from django.conf import settings

class vision_institutionAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = vision_institution.objects.all().order_by('description')
    serializer_class = I_vision_institutionSerializers
    filterset_class = vision_institutionFilter
    search_fields = [
        'id',
        'description',
        'admin_id'
        ]
    permit_list_expands = []
    
    # def get_queryset(self):
    #     """
    #     Override get_queryset to add custom search functionality
    #     that includes representant fields from admin_user_new
    #     """
    #     queryset = super().get_queryset()
    #     search_param = self.request.query_params.get('search', None)
        
    #     if search_param:
    #         from gestionUtilisateur.modules.admin_user.models import admin_user_new
    #         from django.db.models import Q
            
    #         # Recherche dans les champs de vision_institution
    #         q_objects = Q(description__icontains=search_param) | Q(code__icontains=search_param)
            
    #         # Recherche dans les champs du representant
    #         codes_from_representant = admin_user_new.objects.filter(
    #             Q(nom__icontains=search_param) |
    #             Q(prenom__icontains=search_param) |
    #             Q(log_in__icontains=search_param) |
    #             Q(telephone__icontains=search_param) |
    #             Q(email_pro__icontains=search_param)
    #         ).values_list('code_societe', flat=True)
            
    #         if codes_from_representant:
    #             q_objects |= Q(code__in=codes_from_representant)
            
    #         queryset = queryset.filter(q_objects)
        
    #     return queryset
    
    # def create(self, request, *args, **kwargs):
    #     # Utilisation d'une transaction atomique pour garantir l'intégrité des données
    #     with transaction.atomic():
    #         serializer = self.serializer_class(data=request.data)
    #         serializer.is_valid(raise_exception=True)
            
    #         institution = serializer.save()

    #         now = datetime.now()
    #         code = f"UID{now.strftime('%d')}{now.strftime('%m')}{institution.id:04d}"

    #         institution.code = code
    #         institution.save()

    #         # création admin user
    #         password_hash = make_password("12345")
    #         data_user = {
    #             "log_in": request.data.get('email'),
    #             "nom": request.data.get('nom'),
    #             "prenom": request.data.get('prenom'),  
    #             "telephone": request.data.get('telephone'),
    #             "code_societe": code,
    #             "password": password_hash,
    #             "is_active": 1,
    #             "profil_id": 2,
    #             "color": request.data.get('color',"#196c92"),
    #         }

    #         admin_serializer = I_AdminUserSerializer2(data=data_user)
    #         admin_serializer.is_valid(raise_exception=True)
    #         admin_serializer.save()

    #     return Response(
    #         {"detail": "Enregistrement effectué avec succès.", "code": code},
    #         status=201
    #     )
        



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
                        # We map id_variable_cible -> description (Year) to populate the dict
                        valeurs_queryset = vision_valuer_cible.objects.filter(
                            id_indicateur_cible=ind_cib
                        ).select_related('id_variable_cible')
                        
                        valeurs_map = {
                            v.id_variable_cible.description: v.valeur_cible 
                            for v in valeurs_queryset if v.id_variable_cible
                        }
                        
                        ind_cib_data = {
                            "numero": f"{obj_index}.{ind_eff_index}.{ind_cib_index}",
                            "indicateur_cible": ind_cib.description,
                            "valeurs_cible": {
                                "VALEUR_CIBLE_2031": valeurs_map.get("2031"),
                                "VALEUR_CIBLE_2032": valeurs_map.get("2032"),
                                "VALEUR_CIBLE_2033": valeurs_map.get("2033"),
                                "VALEUR_CIBLE_2034": valeurs_map.get("2034"),
                                "VALEUR_CIBLE_2035": valeurs_map.get("2035"),
                                "VALEUR_CIBLE_2036": valeurs_map.get("2036"),
                                "VALEUR_CIBLE_2037": valeurs_map.get("2037"),
                                "VALEUR_CIBLE_2038": valeurs_map.get("2038"),
                                "VALEUR_CIBLE_2039": valeurs_map.get("2039"),
                                "VALEUR_CIBLE_2040": valeurs_map.get("2040"),
                                "VALEUR_CIBLE_2050": valeurs_map.get("2050"),
                                "VALEUR_CIBLE_2060": valeurs_map.get("2060"),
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

                # Valeurs cibles - INSERTION RESTORED WITH NORMALIZED SCHEMA
                # Mapping columns to years
                years_mapping = [
                    (5, "2031"), (6, "2032"), (7, "2033"), (8, "2034"),
                    (9, "2035"), (10, "2036"), (11, "2037"), (12, "2038"),
                    (13, "2039"), (14, "2040"), (15, "2050"), (16, "2060")
                ]

                for col_idx, year_str in years_mapping:
                    # Get or create the variable reference
                    variable_cible, _ = vision_variable_cible.objects.get_or_create(description=year_str)
                    
                    # Create the value record
                    vision_valuer_cible.objects.create(
                        id_indicateur_cible=indicateur_cible,
                        id_variable_cible=variable_cible,
                        valeur_cible=row.iloc[col_idx]
                    )

        return Response({"message": "Données insérées avec succès"}, status=201)

    except Exception as e:
        return Response(
            {"error": str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )