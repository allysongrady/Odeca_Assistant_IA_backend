from .models import vision_institution
from .serialisers import I_vision_institutionSerializers, vision_institutionSerializers
from .filter import vision_institutionFilter
from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from gestionUtilisateur.utils import DynamicExpandMixin
from rest_flex_fields.views import FlexFieldsModelViewSet

from rest_framework.decorators import api_view, action
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from vison_app.modules.vision_valuer_cible.models import *
from vison_app.modules.vision_pilier.models import *
from vison_app.modules.vision_objectif.models import *
from vison_app.modules.vision_objectif_indicateur_effet.models import *
from vison_app.modules.vision_variable_cible.models import *
from vison_app.modules.vision_indicateur_cible.models import *
from gestionUtilisateur.modules.admin_user.serialisers import I_AdminUserSerializer2
from gestionUtilisateur.modules.admin_user.models import admin_user_new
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
    
    @action(detail=True, methods=['get'], url_path='structure-complete')
    def structure_complete(self, request, pk=None):
        """
        Endpoint personnalisé pour récupérer la structure complète:
        Institution → Piliers → Objectifs → Indicateurs Effet → Indicateurs Cible
        
        Usage: GET /vision_institution/{id}/structure-complete/
        """
        try:
            institution = self.get_object()
            
            # Serialiser l'admin
            admin_data = None
            if institution.admin_id:
                admin_data = {
                    "admin_id": institution.admin_id.admin_id,
                    "nom": institution.admin_id.nom,
                    "prenom": institution.admin_id.prenom,
                    "log_in": institution.admin_id.log_in,
                    "telephone": institution.admin_id.telephone,
                    "email_pro": institution.admin_id.email_pro,
                    "photo": institution.admin_id.photo,
                    "is_active": institution.admin_id.is_active,
                    "code_societe": institution.admin_id.code_societe,
                    "is_superuser": institution.admin_id.is_superuser,
                    "date_create": institution.admin_id.date_create,
                    "color": institution.admin_id.color,
                    "client_id": institution.admin_id.client_id,
                    "profil_id": institution.admin_id.profil_id.profil_id if institution.admin_id.profil_id else None,
                    "fonction_id": institution.admin_id.fonction_id.id if institution.admin_id.fonction_id else None,
                }
            
            # Récupérer les piliers
            piliers = vision_pilier.objects.filter(id_institution=institution).order_by('id')
            piliers_data = []
            
            for pilier in piliers:
                # Récupérer les objectifs
                objectifs = vision_objectif.objects.filter(id_pilier=pilier).order_by('id')
                objectifs_data = []
                
                for objectif in objectifs:
                    # Récupérer les indicateurs d'effet
                    indicateurs_effet = vision_objectif_indicateur_effet.objects.filter(
                        id_objectif=objectif
                    ).order_by('id')
                    indicateurs_effet_data = []
                    
                    for ind_effet in indicateurs_effet:
                        # Récupérer les indicateurs cible
                        indicateurs_cible = vision_indicateur_cible.objects.filter(
                            id_indicateur_effet=ind_effet
                        ).order_by('id')
                        indicateurs_cible_data = []
                        
                        for ind_cible in indicateurs_cible:
                            # Récupérer les valeurs cibles
                            valeurs_cibles = vision_valuer_cible.objects.filter(
                                id_indicateur_cible=ind_cible
                            ).select_related('id_variable_cible')
                            
                            variable_cible_data = None
                            if valeurs_cibles.exists():
                                # Prendre la première variable cible comme exemple
                                first_valeur = valeurs_cibles.first()
                                if first_valeur and first_valeur.id_variable_cible:
                                    variable_cible_data = {
                                        "id": first_valeur.id_variable_cible.id,
                                        "description": first_valeur.id_variable_cible.description
                                    }
                            
                            indicateurs_cible_data.append({
                                "id": ind_cible.id,
                                "id_indicateur_cible": ind_cible.id_indicateur_cible.id if ind_cible.id_indicateur_cible else None,
                                "valeur_cible": valeurs_cibles.first().valeur_cible if valeurs_cibles.exists() else None,
                                "description": ind_cible.description,
                                "variable_cible": variable_cible_data
                            })
                        
                        indicateurs_effet_data.append({
                            "id": ind_effet.id,
                            "id_indicateur_effet": ind_effet.id_indicateur_effet.id if ind_effet.id_indicateur_effet else None,
                            "code": getattr(ind_effet, 'code', None),
                            "indicateurs_cible": indicateurs_cible_data
                        })
                    
                    objectifs_data.append({
                        "id": objectif.id,
                        "id_objectif": objectif.id_objectif.id if objectif.id_objectif else None,
                        "code": getattr(objectif, 'code', None),
                        "indicateurs_effet": indicateurs_effet_data
                    })
                
                piliers_data.append({
                    "id": pilier.id,
                    "id_pilier": pilier.id_pilier.id if pilier.id_pilier else None,
                    "code": getattr(pilier, 'code', None),
                    "objectifs": objectifs_data
                })
            
            result = {
                "institution": {
                    "id": institution.id,
                    "description": institution.description,
                    "sigle": institution.sigle,
                    "admin": admin_data,
                    "piliers": piliers_data
                }
            }
            
            return Response(result, status=status.HTTP_200_OK)
            
        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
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


@api_view(['GET'])
def get_institution_structure_complete(request):
    """
    Endpoint pour récupérer la structure complète des institutions:
    Institution → Piliers → Objectifs → Indicateurs Effet → Indicateurs Cible
    
    Usage: 
    - GET /institution-structure-complete/ (toutes les institutions)
    - GET /institution-structure-complete/?institution_id=1 (une institution spécifique)
    - GET /institution-structure-complete/?expand=pilier,objectif,effet,cible (avec expansions)
    
    Paramètres expand disponibles:
    - pilier: Expand id_pilier (vision_glob_pilier)
    - objectif: Expand id_objectif (vision_glob_objectif)
    - effet: Expand id_indicateur_effet (vision_glob_indicateur_effet)
    - cible: Expand id_indicateur_cible (vision_glob_indicateur_cible)
    - all: Expand tous les champs
    """
    try:
        # Récupérer les paramètres
        institution_id = request.GET.get('institution_id', None)
        expand_param = request.GET.get('expand', '')
        expand_list = [e.strip() for e in expand_param.split(',') if e.strip()]
        
        # Déterminer quels champs expand
        expand_all = 'all' in expand_list
        expand_pilier = expand_all or 'pilier' in expand_list
        expand_objectif = expand_all or 'objectif' in expand_list
        expand_effet = expand_all or 'effet' in expand_list
        expand_cible = expand_all or 'cible' in expand_list
        
        if institution_id:
            institutions = vision_institution.objects.filter(id=institution_id)
        else:
            institutions = vision_institution.objects.all().order_by('id')
        
        institutions_data = []
        
        for institution in institutions:
            # Serialiser l'admin
            admin_data = None
            if institution.admin_id:
                # Gérer le champ photo (FileField)
                photo_value = None
                try:
                    if institution.admin_id.photo and hasattr(institution.admin_id.photo, 'url'):
                        photo_value = institution.admin_id.photo.url
                    elif institution.admin_id.photo:
                        photo_value = str(institution.admin_id.photo)
                except (ValueError, AttributeError):
                    photo_value = None
                
                admin_data = {
                    "admin_id": institution.admin_id.admin_id,
                    "nom": institution.admin_id.nom,
                    "prenom": institution.admin_id.prenom,
                    "log_in": institution.admin_id.log_in,
                    "telephone": institution.admin_id.telephone,
                    "email_pro": institution.admin_id.email_pro,
                    "photo": photo_value,
                    "is_active": institution.admin_id.is_active,
                    "code_societe": institution.admin_id.code_societe,
                    "is_superuser": institution.admin_id.is_superuser,
                    "date_create": institution.admin_id.date_create,
                    "color": institution.admin_id.color,
                    "client_id": institution.admin_id.client_id,
                    "profil_id": institution.admin_id.profil_id.profil_id if institution.admin_id.profil_id else None,
                    "fonction_id": institution.admin_id.fonction_id.id if institution.admin_id.fonction_id else None,
                }
            
            # Récupérer les piliers
            piliers = vision_pilier.objects.filter(id_institution=institution).select_related('id_pilier').order_by('id')
            piliers_data = []
            
            for pilier in piliers:
                # Expand id_pilier si demandé
                pilier_glob_data = None
                if expand_pilier and pilier.id_pilier:
                    pilier_glob_data = {
                        "id": pilier.id_pilier.id,
                        "description": pilier.id_pilier.description,
                        "code": getattr(pilier.id_pilier, 'code', None),
                    }
                
                # Récupérer les objectifs
                objectifs = vision_objectif.objects.filter(id_pilier=pilier).select_related('id_objectif').order_by('id')
                objectifs_data = []
                
                for objectif in objectifs:
                    # Expand id_objectif si demandé
                    objectif_glob_data = None
                    if expand_objectif and objectif.id_objectif:
                        objectif_glob_data = {
                            "id": objectif.id_objectif.id,
                            "description": objectif.id_objectif.description,
                            "code": getattr(objectif.id_objectif, 'code', None),
                        }
                    
                    # Récupérer les indicateurs d'effet
                    indicateurs_effet = vision_objectif_indicateur_effet.objects.filter(
                        id_objectif=objectif
                    ).select_related('id_indicateur_effet').order_by('id')
                    indicateurs_effet_data = []
                    
                    for ind_effet in indicateurs_effet:
                        # Expand id_indicateur_effet si demandé
                        effet_glob_data = None
                        if expand_effet and ind_effet.id_indicateur_effet:
                            effet_glob_data = {
                                "id": ind_effet.id_indicateur_effet.id,
                                "description": ind_effet.id_indicateur_effet.description,
                                "code": getattr(ind_effet.id_indicateur_effet, 'code', None),
                            }
                        
                        # Récupérer les indicateurs cible
                        indicateurs_cible = vision_indicateur_cible.objects.filter(
                            id_indicateur_effet=ind_effet
                        ).select_related('id_indicateur_cible').order_by('id')
                        indicateurs_cible_data = []
                        
                        for ind_cible in indicateurs_cible:
                            # Expand id_indicateur_cible si demandé
                            cible_glob_data = None
                            if expand_cible and ind_cible.id_indicateur_cible:
                                cible_glob_data = {
                                    "id": ind_cible.id_indicateur_cible.id,
                                    "description": ind_cible.id_indicateur_cible.description,
                                    "code": getattr(ind_cible.id_indicateur_cible, 'code', None),
                                }
                            
                            # Récupérer les valeurs cibles
                            valeurs_cibles = vision_valuer_cible.objects.filter(
                                id_indicateur_cible=ind_cible
                            ).select_related('id_variable_cible')
                            
                            variable_cible_data = None
                            valeur_cible = None
                            
                            if valeurs_cibles.exists():
                                first_valeur = valeurs_cibles.first()
                                valeur_cible = first_valeur.valeur_cible
                                if first_valeur.id_variable_cible:
                                    variable_cible_data = {
                                        "id": first_valeur.id_variable_cible.id,
                                        "description": first_valeur.id_variable_cible.description
                                    }
                            
                            # Récupérer la description depuis vision_glob_indicateur_cible
                            description = None
                            if ind_cible.id_indicateur_cible:
                                description = ind_cible.id_indicateur_cible.description
                            
                            cible_item = {
                                "id": ind_cible.id,
                                "id_indicateur_cible": ind_cible.id_indicateur_cible.id if ind_cible.id_indicateur_cible else None,
                                "valeur_cible": valeur_cible,
                                "description": description,
                                "code": ind_cible.code,
                                "variable_cible": variable_cible_data
                            }
                            
                            # Ajouter l'expansion si demandée
                            if cible_glob_data:
                                cible_item["indicateur_cible_details"] = cible_glob_data
                            
                            indicateurs_cible_data.append(cible_item)
                        
                        effet_item = {
                            "id": ind_effet.id,
                            "id_indicateur_effet": ind_effet.id_indicateur_effet.id if ind_effet.id_indicateur_effet else None,
                            "code": getattr(ind_effet, 'code', None),
                            "indicateurs_cible": indicateurs_cible_data
                        }
                        
                        # Ajouter l'expansion si demandée
                        if effet_glob_data:
                            effet_item["indicateur_effet_details"] = effet_glob_data
                        
                        indicateurs_effet_data.append(effet_item)
                    
                    objectif_item = {
                        "id": objectif.id,
                        "id_objectif": objectif.id_objectif.id if objectif.id_objectif else None,
                        "code": getattr(objectif, 'code', None),
                        "indicateurs_effet": indicateurs_effet_data
                    }
                    
                    # Ajouter l'expansion si demandée
                    if objectif_glob_data:
                        objectif_item["objectif_details"] = objectif_glob_data
                    
                    objectifs_data.append(objectif_item)
                
                pilier_item = {
                    "id": pilier.id,
                    "id_pilier": pilier.id_pilier.id if pilier.id_pilier else None,
                    "code": getattr(pilier, 'code', None),
                    "objectifs": objectifs_data
                }
                
                # Ajouter l'expansion si demandée
                if pilier_glob_data:
                    pilier_item["pilier_details"] = pilier_glob_data
                
                piliers_data.append(pilier_item)
            
            institutions_data.append({
                "id": institution.id,
                "description": institution.description,
                "sigle": institution.sigle,
                "admin": admin_data,
                "piliers": piliers_data
            })
        
        # Si une seule institution demandée, retourner directement l'objet
        if institution_id and len(institutions_data) == 1:
            result = {"institution": institutions_data[0]}
        else:
            result = {"institutions": institutions_data}
        
        return Response(result, status=status.HTTP_200_OK)
        
    except Exception as e:
        return Response(
            {"error": str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
