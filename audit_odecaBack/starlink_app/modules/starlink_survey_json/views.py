from .models import starlink_survey_json
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import Insertstarlink_survey_jsonSerializer
from cafe_app.utils import CustomPagination

from rest_framework.decorators import api_view ,permission_classes
from rest_framework import permissions
import json
from rest_framework.response import Response
from rest_framework import status
from ..starlink_survey.serialisers import I_starlink_surveySerializer
from ..starlink_survey.models import starlink_survey


from datetime import datetime
from django.db import transaction
from rest_framework.permissions import AllowAny



class starlink_survey_jsonAPIView(FlexFieldsModelViewSet):
    queryset = starlink_survey_json.objects.all().order_by('date_insertion')
    serializer_class = Insertstarlink_survey_jsonSerializer
    paggination_class = CustomPagination
    


@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def starlink_survey_json_insert(request):
    objet_envoye_json = json.dumps(request.data)  # Convertir l'objet JSON en une chaîne JSON valide

    # Assigner un nom à l'objet envoyé sous la clé "JSON" 
    data = {"data_json": objet_envoye_json}
    starlink_survey_json = Insertstarlink_survey_jsonSerializer(data=data)
    if starlink_survey_json.is_valid(raise_exception=True):
        starlink_survey_json.save()
       
        return Response({"message": "Données enregistrées avec succès"}, status=status.HTTP_200_OK)
    


# @api_view(['GET'])
# @permission_classes([AllowAny])
# def traitement_starlink_survey_auto(request):
#     try:
#         starlink_survey_json_ = starlink_survey_json.objects.filter(traite=False)
        
#         if not starlink_survey_json_.exists():
#             return Response({
#                 "message": "Aucun enregistrement non traité trouvé.",
#                 "count": 0
#             }, status=status.HTTP_200_OK)

#         results = []
        
#         for record in starlink_survey_json_:
#             try:
#                 with transaction.atomic():
#                     # Parser le JSON - Gérer les deux cas (string ou dict)
#                     # Parser le JSON - Gérer le double encodage
#                     data_json_raw = record.data_json
                    
#                     x=data_json_raw
#                     k= json.loads(x)
#                     # Extraire les données GPS
#                     # gps_str = k["installation_starlink/info_general/gps"]
#                     ma_list = k["_geolocation", []]
                  
                    
#                     # Mapper les données du JSON vers le modèle
#                     data = {
#                         # Dates et heures
#                         # 'date_survey': k["today"],
#                         'heure_arrive': k["installation_starlink/info_general/heure_arrive"],
#                         'heure_debut': k["installation_starlink/info_general/heure_debut_installation"],
#                         'heure_fin': k["installation_starlink/info_general/heure_fin_installation"],
#                         'heure_depart': k["installation_starlink/info_general/heure_depart"],
                        
#                         # Informations client
#                         'nom_client': k["installation_starlink/info_general/nom_client"],
#                         'site': k["installation_starlink/info_general/site"],
#                         'adresse_site': k["installation_starlink/info_general/adresse_site"],
#                         'personne_contact': k["installation_starlink/info_general/personne_contact_nom"],
#                         'telephone': k["installation_starlink/info_general/telephone"],
#                         'adresse_email': k["installation_starlink/info_general/adressemail"],
                        
#                         # Coordonnées GPS
#                         "latitude": ma_list[0] if len(ma_list) > 0 else "-1",
#                         "longitude": ma_list[1] if len(ma_list) > 1 else "-1",
                        
#                         # IDs relationnels (entiers)
#                         'visibilite_id': int(k["installation_starlink/analyse_site/visibilite_id"]),
#                         'travail_id': int(k["installation_starlink/analyse_site/travail_id"]),
#                         'obtacle_id': int(k["installation_starlink/analyse_site/obstacle_id"]),
#                         'securite_id': int(k["installation_starlink/analyse_site/securite_id"]),
#                         'acces_dispose_id': int(k["installation_starlink/verification/acces_dispose_id"]),
                        
#                         # Clés étrangères (IDs à convertir en objets)
#                         'province_id_id': int(k["installation_starlink/info_general/province_id"]),
#                         'commune_id_id': int(k["installation_starlink/info_general/commune_id"]),
#                         'zone_id_id': int(k["installation_starlink/info_general/zone_id"]),
#                         'colline_id_id': int(k["installation_starlink/info_general/colline_id"]),
#                         'emplacement_id_id': int(k["installation_starlink/analyse_site/emplacement_id"]),
#                         'obtacle_trouve_id_id': int(k["installation_starlink/analyse_site/obstacletrouve_id"]),
#                         'travaux_id_id': int(k["installation_starlink/analyse_site/traveaux_id"]),
#                         'raison_migration_starlink_id_id': int(k["installation_starlink/verification/migre_starlink_id"]),
#                         'technologie_utilise_id_id': int(k["installation_starlink/verification/technologie_utilise"]),
                        
#                         # Champs texte/autres
#                         'autre_visibilite': k["installation_starlink/analyse_site/autre_visibilite"],
#                         'autre_emplacement': k["installation_starlink/analyse_site/autre_emplacement"],
#                         'autre_obtacle': k["installation_starlink/analyse_site/autre_obtacle"],
#                         'source_alimentaire': k["installation_starlink/analyse_site/source_alimentation"],
#                         'autre_securite': k["installation_starlink/analyse_site/autre_securite"],
#                         'autre_travaux': k["installation_starlink/analyse_site/autre_travaux"],
#                         'autre_technologie_utiliser': k["installation_starlink/verification/autre_technologie"],
#                         'bande_passante': k["installation_starlink/verification/bande_passante"],
#                         'autre_migre_starlink': k["installation_starlink/verification/autre_migre_starlink"],
#                         'autre_chemin_cable': k["installation_starlink/analyse_site/autre_chemin_cable"],
#                         'observation': k["installation_starlink/besoin_connectivite/observabilite"],
                        
#                         # Petits entiers
#                         'hauteur_approximative': (k["installation_starlink/analyse_site/auteur_approximite"]),
#                         'presence_animaux': (k["installation_starlink/besoin_connectivite/presence_animaux"]),
#                         'incident': (k["installation_starlink/besoin_connectivite/incident_id"]),
#                         'connexion_actuel': (k["installation_starlink/verification/connexion_actuel"]),
#                         'reseau_wifi': (k["installation_starlink/besoin_connectivite/reseau_wifi"]),
#                         'chemin_cable': (k["installation_starlink/analyse_site/chemin_site"]),
#                         'nombre_appareil': float(k["installation_starlink/besoin_connectivite/nombre_appareil"]),
                        
#                         # Device et référence
#                         'deviceid': k["deviceid"],
#                         'reference_commande': k["installation_starlink/besoin_connectivite/reference_commande"],
#                         'animal': k["installation_starlink/besoin_connectivite/autre_animaux"],
#                         'incident_description': k["installation_starlink/besoin_connectivite/preciser_incident"],
                        
#                         # Lien vers le JSON source - Utiliser record.id (clé primaire)
#                         'id_json': record,  # Passe l'objet directement, Django gérera l'ID
#                     }
                    
#                     # Créer l'instance du modèle
#                     survey = starlink_survey.objects.create(**data)
                    
#                     # Marquer comme traité
#                     record.traite = True
#                     record.save()
                    
#                     results.append({
#                         "survey_id": survey.survey_id,
#                         "json_id": record.id_json,
#                         "nom_client": survey.nom_client,
#                         "status": "success"
#                     })
                    
#             except Exception as e:
#                 import traceback
#                 error_details = traceback.format_exc()
#                 results.append({
#                     "json_id": record.id_json if hasattr(record, 'id_json') else 'unknown',
#                     "status": "error",
#                     "error": str(e),
#                     "traceback": error_details  # Pour débogage
#                 })
#                 continue
        
#         return Response({
#             "message": "Traitement terminé",
#             "total": len(starlink_survey_json_),
#             "results": results
#         }, status=status.HTTP_200_OK)
        
#     except Exception as e:
#         import traceback
#         return Response({
#             "message": "Erreur lors du traitement.",
#             "error": str(e),
#             "traceback": traceback.format_exc()
#         }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

from datetime import datetime
from starlink_app.modules.starlink_survey_techniciens.models import starlink_survey_techniciens

@api_view(['GET'])
@permission_classes([AllowAny])
def traitement_starlink_survey_auto(request):
    try:
        starlink_survey_json_ = starlink_survey_json.objects.filter(traite=False)
        
        if not starlink_survey_json_.exists():
            return Response({
                "message": "Aucun enregistrement non traité trouvé.",
                "count": 0
            }, status=status.HTTP_200_OK)

        results = []
        
        def extract_time(datetime_str):
            """Extrait l'heure au format HH:MM:SS depuis un datetime ISO 8601"""
            if not datetime_str:
                return None
            try:
                # Nettoyer les espaces non-breaking (\xa0)
                datetime_str = datetime_str.strip().replace('\xa0', '')
                # Parser la date ISO 8601
                dt = datetime.fromisoformat(datetime_str)
                # Retourner uniquement l'heure au format HH:MM:SS
                return dt.strftime('%H:%M:%S')
            except (ValueError, AttributeError):
                return None
        
        for record in starlink_survey_json_:
            try:
                with transaction.atomic():
                    # Parser le JSON - Gérer le double encodage
                    data_json_raw = record.data_json
                    
                    # Premier décodage si c'est une string
                    if isinstance(data_json_raw, str):
                        x = json.loads(data_json_raw)
                    else:
                        x = data_json_raw
                    
                    # Deuxième décodage si encore une string
                    if isinstance(x, str):
                        k = json.loads(x)
                    else:
                        k = x
                    
                    # Extraire les données GPS avec gestion d'erreur
                    ma_list = k.get("_geolocation", [])
                  
                    
                    # Mapper les données du JSON vers le modèle avec valeurs par défaut
                    data = {
                        # Dates et heures - CONVERSION AU BON FORMAT
                        'heure_arrive': extract_time(k.get("installation_starlink/info_general/heure_arrive", "")),
                        'heure_debut': extract_time(k.get("installation_starlink/info_general/heure_debut_installation", "")),
                        'heure_fin': extract_time(k.get("installation_starlink/info_general/heure_fin_installation", "")),
                        'heure_depart': extract_time(k.get("installation_starlink/info_general/heure_depart", "")),
                        'date_survey': k.get("installation_starlink/info_general/date_installation", ""),
                        # Informations client
                        'nom_client': k.get("installation_starlink/info_general/nom_client", ""),
                        'site': k.get("installation_starlink/info_general/site", ""),
                        'adresse_site': k.get("installation_starlink/info_general/adresse_site", ""),
                        'personne_contact': k.get("installation_starlink/info_general/personne_contact_nom", ""),
                        'telephone': k.get("installation_starlink/info_general/telephone", ""),
                        'adresse_email': k.get("installation_starlink/info_general/adressemail", ""),
                        
                        # Coordonnées GPS
                        "latitude": ma_list[0] if len(ma_list) > 0 else -1,
                        "longitude": ma_list[1] if len(ma_list) > 1 else -1,
                        
                        # IDs relationnels (entiers)
                        'visibilite_id': int(k.get("installation_starlink/analyse_site/visibilite_id", 0)),
                        'travail_id': int(k.get("installation_starlink/analyse_site/travail_id", 0)),
                        'obtacle_id': int(k.get("installation_starlink/analyse_site/obstacle_id", 0)),
                        'securite_id': int(k.get("installation_starlink/analyse_site/securite_id", 0)),
                        'acces_dispose_id': int(k.get("installation_starlink/verification/acces_dispose_id", 0)),
                        
                        # Clés étrangères (IDs à convertir en objets)
                        'province_id_id': int(k.get("installation_starlink/info_general/province_id", 0)),
                        'commune_id_id': int(k.get("installation_starlink/info_general/commune_id", 0)),
                        'zone_id_id': int(k.get("installation_starlink/info_general/zone_id", 0)),
                        'colline_id_id': int(k.get("installation_starlink/info_general/colline_id", 0)),
                        'emplacement_id_id': int(k.get("installation_starlink/analyse_site/emplacement_id", 0)),
                        'obtacle_trouve_id_id': int(k.get("installation_starlink/analyse_site/obstacletrouve_id", 0)),
                        'travaux_id_id': int(k.get("installation_starlink/analyse_site/traveaux_id", 0)),
                        'raison_migration_starlink_id_id': int(k.get("installation_starlink/verification/migre_starlink_id", 0)),
                        'technologie_utilise_id_id': int(k.get("installation_starlink/verification/technologie_utilise", 0)),
                        
                        # Champs texte/autres avec valeurs par défaut
                        'autre_visibilite': k.get("installation_starlink/analyse_site/autre_visibilite", ""),
                        'autre_emplacement': k.get("installation_starlink/analyse_site/autre_emplacement", ""),
                        'autre_obtacle': k.get("installation_starlink/analyse_site/autre_obtacle", ""),
                        'source_alimentaire': k.get("installation_starlink/analyse_site/source_alimentation", ""),
                        'autre_securite': k.get("installation_starlink/analyse_site/autre_securite", ""),
                        'autre_travaux': k.get("installation_starlink/analyse_site/autre_travaux", ""),
                        'autre_technologie_utiliser': k.get("installation_starlink/verification/autre_technologie", ""),
                        'bande_passante': k.get("installation_starlink/verification/bande_passante", ""),
                        'autre_migre_starlink': k.get("installation_starlink/verification/autre_migre_starlink", ""),
                        'autre_chemin_cable': k.get("installation_starlink/analyse_site/autre_chemin_cable", ""),
                        'observation': k.get("installation_starlink/besoin_connectivite/observabilite", ""),
                        
                        # Petits entiers
                        'hauteur_approximative': int(k.get("installation_starlink/analyse_site/auteur_approximite", 0)),
                        'presence_animaux': int(k.get("installation_starlink/besoin_connectivite/presence_animaux", 0)),
                        'incident': int(k.get("installation_starlink/besoin_connectivite/incident_id", 0)),
                        'connexion_actuel': int(k.get("installation_starlink/verification/connexion_actuel", 0)),
                        'reseau_wifi': int(k.get("installation_starlink/besoin_connectivite/reseau_wifi", 0)),
                        'chemin_cable': int(k.get("installation_starlink/analyse_site/chemin_site", 0)),
                        'nombre_appareil': float(k.get("installation_starlink/besoin_connectivite/nombre_appareil", 0)),
                        
                        # Device et référence
                        'deviceid': k.get("deviceid", ""),
                        'reference_commande': k.get("installation_starlink/besoin_connectivite/reference_commande", ""),
                        'animal': k.get("installation_starlink/besoin_connectivite/autre_animaux", ""),
                        'incident_description': k.get("installation_starlink/besoin_connectivite/preciser_incident", ""),
                        
                        # Lien vers le JSON source
                        'id_json': record,
                    }
                    
                    # Créer l'instance du modèle
                    survey = starlink_survey.objects.create(**data)
                    
                    # Marquer comme traité
                    record.traite = True
                    record.save()
                    
                    #===================================starlink_survey_techniciens==========================================================
                    installation_starlink_techniciens=k.get("installation_starlink/techniciens",[])
                    for item in installation_starlink_techniciens:
                        data={
                            "survey_id":survey,
                            "id_technicien":item.get("installation_starlink/techniciens/technicien_affecte", None),
                            "autre_technicien":item.get("installation_starlink/techniciens/autre_technicien", None),
                            "signature":item.get("installation_starlink/techniciens/signature_technicien", ""),
                        }
                        starlink_survey_techniciens.objects.create(**data)
                        
                    
                    #=============================================================================================
             
                    results.append({
                        "survey_id": survey.survey_id,
                        "json_id": record.id_json,
                        "nom_client": survey.nom_client,
                        "status": "success"
                    })
                    
            except Exception as e:
                import traceback
                error_details = traceback.format_exc()
                results.append({
                    "json_id": record.id_json if hasattr(record, 'id_json') else 'unknown',
                    "status": "error",
                    "error": str(e),
                    "traceback": error_details
                })
                continue
        
        return Response({
            "message": "Traitement terminé",
            "total": len(starlink_survey_json_),
            "results": results
        }, status=status.HTTP_200_OK)
        
    except Exception as e:
        import traceback
        return Response({
            "message": "Erreur lors du traitement.",
            "error": str(e),
            "traceback": traceback.format_exc()
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


# Fonctions utilitaires

def parse_date(date_str):
    """Parse une date au format ISO ou simple."""
    if not date_str:
        return None
    try:
        return datetime.fromisoformat(date_str.replace('Z', '+00:00')).date()
    except:
        try:
            return datetime.strptime(date_str, '%Y-%m-%d').date()
        except:
            return None


def parse_time(time_str):
    """Parse une heure au format ISO."""
    if not time_str:
        return None
    try:
        dt = datetime.fromisoformat(time_str.replace('Z', '+00:00'))
        return dt.time()
    except:
        return None


def parse_int(value):
    """Parse un entier de manière sécurisée."""
    if not value:
        return None
    try:
        return int(value)
    except (ValueError, TypeError):
        return None


def extract_gps(gps_str):
    """Extrait latitude et longitude depuis la chaîne GPS."""
    if not gps_str:
        return None, None
    try:
        parts = gps_str.split()
        if len(parts) >= 2:
            return parts[0], parts[1]
    except:
        pass
    return None, None
