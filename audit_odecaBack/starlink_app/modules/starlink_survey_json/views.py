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

# from datetime import datetime
# from starlink_app.modules.starlink_survey_techniciens.models import starlink_survey_techniciens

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
        
#         def extract_time(datetime_str):
#             """Extrait l'heure au format HH:MM:SS depuis un datetime ISO 8601"""
#             if not datetime_str:
#                 return None
#             try:
#                 # Nettoyer les espaces non-breaking (\xa0)
#                 datetime_str = datetime_str.strip().replace('\xa0', '')
#                 # Parser la date ISO 8601
#                 dt = datetime.fromisoformat(datetime_str)
#                 # Retourner uniquement l'heure au format HH:MM:SS
#                 return dt.strftime('%H:%M:%S')
#             except (ValueError, AttributeError):
#                 return None
        
#         for record in starlink_survey_json_:
#             try:
#                 with transaction.atomic():
#                     # Parser le JSON - Gérer le double encodage
#                     data_json_raw = record.data_json
                    
#                     # Premier décodage si c'est une string
#                     if isinstance(data_json_raw, str):
#                         x = json.loads(data_json_raw)
#                     else:
#                         x = data_json_raw
                    
#                     # Deuxième décodage si encore une string
#                     if isinstance(x, str):
#                         k = json.loads(x)
#                     else:
#                         k = x
                    
#                     # Extraire les données GPS avec gestion d'erreur
#                     ma_list = k.get("_geolocation", [])
                  
                    
#                     # Mapper les données du JSON vers le modèle avec valeurs par défaut
#                     data = {
#                         # Dates et heures - CONVERSION AU BON FORMAT
#                         'heure_arrive': extract_time(k.get("installation_starlink/info_general/heure_arrive", "")),
#                         'heure_debut': extract_time(k.get("installation_starlink/info_general/heure_debut_installation", "")),
#                         'heure_fin': extract_time(k.get("installation_starlink/info_general/heure_fin_installation", "")),
#                         'heure_depart': extract_time(k.get("installation_starlink/info_general/heure_depart", "")),
#                         'date_survey': k.get("installation_starlink/info_general/date_installation", ""),
#                         # Informations client
#                         'nom_client': k.get("installation_starlink/info_general/nom_client", ""),
#                         'site': k.get("installation_starlink/info_general/site", ""),
#                         'adresse_site': k.get("installation_starlink/info_general/adresse_site", ""),
#                         'personne_contact': k.get("installation_starlink/info_general/personne_contact_nom", ""),
#                         'telephone': k.get("installation_starlink/info_general/telephone", ""),
#                         'adresse_email': k.get("installation_starlink/info_general/adressemail", ""),
                        
#                         # Coordonnées GPS
#                         "latitude": ma_list[0] if len(ma_list) > 0 else -1,
#                         "longitude": ma_list[1] if len(ma_list) > 1 else -1,
                        
#                         # IDs relationnels (entiers)
#                         'visibilite_id': int(k.get("installation_starlink/analyse_site/visibilite_id", 0)),
#                         'travail_id': int(k.get("installation_starlink/analyse_site/travail_id", 0)),
#                         'obtacle_id': int(k.get("installation_starlink/analyse_site/obstacle_id", 0)),
#                         'securite_id': int(k.get("installation_starlink/analyse_site/securite_id", 0)),
#                         'acces_dispose_id': int(k.get("installation_starlink/verification/acces_dispose_id", 0)),
                        
#                         # Clés étrangères (IDs à convertir en objets)
#                         'province_id_id': int(k.get("installation_starlink/info_general/province_id", 0)),
#                         'commune_id_id': int(k.get("installation_starlink/info_general/commune_id", 0)),
#                         'zone_id_id': int(k.get("installation_starlink/info_general/zone_id", 0)),
#                         'colline_id_id': int(k.get("installation_starlink/info_general/colline_id", 0)),
#                         'emplacement_id_id': int(k.get("installation_starlink/analyse_site/emplacement_id", 0)),
#                         'obtacle_trouve_id_id': int(k.get("installation_starlink/analyse_site/obstacletrouve_id", 0)),
#                         'travaux_id_id': int(k.get("installation_starlink/analyse_site/traveaux_id", 0)),
#                         'raison_migration_starlink_id_id': int(k.get("installation_starlink/verification/migre_starlink_id", 0)),
#                         'technologie_utilise_id_id': int(k.get("installation_starlink/verification/technologie_utilise", 0)),
                        
#                         # Champs texte/autres avec valeurs par défaut
#                         'autre_visibilite': k.get("installation_starlink/analyse_site/autre_visibilite", ""),
#                         'autre_emplacement': k.get("installation_starlink/analyse_site/autre_emplacement", ""),
#                         'autre_obtacle': k.get("installation_starlink/analyse_site/autre_obtacle", ""),
#                         'source_alimentaire': k.get("installation_starlink/analyse_site/source_alimentation", ""),
#                         'autre_securite': k.get("installation_starlink/analyse_site/autre_securite", ""),
#                         'autre_travaux': k.get("installation_starlink/analyse_site/autre_travaux", ""),
#                         'autre_technologie_utiliser': k.get("installation_starlink/verification/autre_technologie", ""),
#                         'bande_passante': k.get("installation_starlink/verification/bande_passante", ""),
#                         'autre_migre_starlink': k.get("installation_starlink/verification/autre_migre_starlink", ""),
#                         'autre_chemin_cable': k.get("installation_starlink/analyse_site/autre_chemin_cable", ""),
#                         'observation': k.get("installation_starlink/besoin_connectivite/observabilite", ""),
                        
#                         # Petits entiers
#                         'hauteur_approximative': int(k.get("installation_starlink/analyse_site/auteur_approximite", 0)),
#                         'presence_animaux': int(k.get("installation_starlink/besoin_connectivite/presence_animaux", 0)),
#                         'incident': int(k.get("installation_starlink/besoin_connectivite/incident_id", 0)),
#                         'connexion_actuel': int(k.get("installation_starlink/verification/connexion_actuel", 0)),
#                         'reseau_wifi': int(k.get("installation_starlink/besoin_connectivite/reseau_wifi", 0)),
#                         'chemin_cable': int(k.get("installation_starlink/analyse_site/chemin_site", 0)),
#                         'nombre_appareil': float(k.get("installation_starlink/besoin_connectivite/nombre_appareil", 0)),
                        
#                         # Device et référence
#                         'deviceid': k.get("deviceid", ""),
#                         'reference_commande': k.get("installation_starlink/besoin_connectivite/reference_commande", ""),
#                         'animal': k.get("installation_starlink/besoin_connectivite/autre_animaux", ""),
#                         'incident_description': k.get("installation_starlink/besoin_connectivite/preciser_incident", ""),
                        
#                         # Lien vers le JSON source
#                         'id_json': record,
#                     }
                    
#                     # Créer l'instance du modèle
#                     survey = starlink_survey.objects.create(**data)
                    
#                     # Marquer comme traité
#                     record.traite = True
#                     record.save()
                    
#                     #===================================starlink_survey_techniciens==========================================================
#                     installation_starlink_techniciens=k.get("installation_starlink/techniciens",[])
#                     for item in installation_starlink_techniciens:
#                         data={
#                             "survey_id":survey,
#                             "id_technicien":item.get("installation_starlink/techniciens/technicien_affecte", None),
#                             "autre_technicien":item.get("installation_starlink/techniciens/autre_technicien", None),
#                             "signature":item.get("installation_starlink/techniciens/signature_technicien", ""),
#                         }
#                         starlink_survey_techniciens.objects.create(**data)
                        
                    
#                     #=============================================================================================
             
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
#                     "traceback": error_details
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


# # Fonctions utilitaires

# def parse_date(date_str):
#     """Parse une date au format ISO ou simple."""
#     if not date_str:
#         return None
#     try:
#         return datetime.fromisoformat(date_str.replace('Z', '+00:00')).date()
#     except:
#         try:
#             return datetime.strptime(date_str, '%Y-%m-%d').date()
#         except:
#             return None


# def parse_time(time_str):
#     """Parse une heure au format ISO."""
#     if not time_str:
#         return None
#     try:
#         dt = datetime.fromisoformat(time_str.replace('Z', '+00:00'))
#         return dt.time()
#     except:
#         return None


# def parse_int(value):
#     """Parse un entier de manière sécurisée."""
#     if not value:
#         return None
#     try:
#         return int(value)
#     except (ValueError, TypeError):
#         return None


# def extract_gps(gps_str):
#     """Extrait latitude et longitude depuis la chaîne GPS."""
#     if not gps_str:
#         return None, None
#     try:
#         parts = gps_str.split()
#         if len(parts) >= 2:
#             return parts[0], parts[1]
#     except:
#         pass
#     return None, None



import json
import os
import traceback
from datetime import datetime
from django.db import transaction
from django.core.files.base import ContentFile
from requests import get
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
from datetime import datetime
from starlink_app.modules.starlink_survey_techniciens.models import starlink_survey_techniciens
from starlink_app.modules.starlink_survey_utilisation_prevue.models import starlink_survey_utilisation_prevue
from starlink_app.modules.starlink_survey_images.models import starlink_survey_images


# def parse_space_separated_values(value):
#     """Convertit '1 5 8' → [1, 5, 8]"""
#     if not value:
#         return []
    
#     if isinstance(value, list):
#         return [int(x) for x in value if str(x).isdigit()]
    
#     if isinstance(value, str):
#         return [int(x) for x in value.split() if x.strip().isdigit()]
    
#     return []


# def extract_time(datetime_str):
#     """Extrait l'heure au format HH:MM:SS depuis un datetime ISO 8601"""
#     if not datetime_str:
#         return None
#     try:
#         datetime_str = datetime_str.strip().replace('\xa0', '')
#         dt = datetime.fromisoformat(datetime_str)
#         return dt.strftime('%H:%M:%S')
#     except (ValueError, AttributeError):
#         return None


# def download_attachment(attachment_data, attachment_type="photo"):
#     """
#     Télécharge une pièce jointe depuis KoboToolbox
#     Retourne (ContentFile, basename) ou (None, None)
#     """
#     # Choisir la bonne URL selon le type
#     if attachment_type == "signature":
#         url_key = 'download_url'  # URL originale pour signatures
#     else:
#         url_key = 'download_medium_url'  # Medium pour photos
    
#     image_url = attachment_data.get(url_key) or attachment_data.get('download_url')
    
#     if not image_url:
#         return None, None
    
#     # Nettoyer l'URL (espace final dans votre JSON)
#     image_url = image_url.strip()
    
#     try:
#         response = get(image_url, timeout=30)
#         response.raise_for_status()
        
#         # Extraire le vrai nom de fichier
#         full_filename = attachment_data.get('filename', 'image.jpg')
#         basename = os.path.basename(full_filename)
        
#         content = ContentFile(response.content, name=basename)
#         return content, basename
        
#     except Exception as e:
#         print(f"❌ Erreur téléchargement {image_url}: {e}")
#         return None, None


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
#                     # Parser le JSON (gestion double encodage)
#                     data_json_raw = record.data_json
                    
#                     if isinstance(data_json_raw, str):
#                         x = json.loads(data_json_raw)
#                     else:
#                         x = data_json_raw
                    
#                     if isinstance(x, str):
#                         k = json.loads(x)
#                     else:
#                         k = x
                    
#                     # GPS
#                     ma_list = k.get("_geolocation", [])
                    
#                     # Mapper les données
#                     data = {
#                         'heure_arrive': extract_time(k.get("installation_starlink/info_general/heure_arrive", "")),
#                         'heure_debut': extract_time(k.get("installation_starlink/info_general/heure_debut_installation", "")),
#                         'heure_fin': extract_time(k.get("installation_starlink/info_general/heure_fin_installation", "")),
#                         'heure_depart': extract_time(k.get("installation_starlink/info_general/heure_depart", "")),
#                         'date_survey': k.get("installation_starlink/info_general/date_installation", ""),
                        
#                         'nom_client': k.get("installation_starlink/info_general/nom_client", ""),
#                         'site': k.get("installation_starlink/info_general/site", ""),
#                         'adresse_site': k.get("installation_starlink/info_general/adresse_site", ""),
#                         'personne_contact': k.get("installation_starlink/info_general/personne_contact_nom", ""),
#                         'telephone': k.get("installation_starlink/info_general/telephone", ""),
#                         'adresse_email': k.get("installation_starlink/info_general/adressemail", ""),
                        
#                         "latitude": ma_list[0] if len(ma_list) > 0 else -1,
#                         "longitude": ma_list[1] if len(ma_list) > 1 else -1,
                        
#                         'visibilite_id': int(k.get("installation_starlink/analyse_site/visibilite_id", 0)),
#                         'travail_id': int(k.get("installation_starlink/analyse_site/travail_id", 0)),
#                         'obtacle_id': int(k.get("installation_starlink/analyse_site/obstacle_id", 0)),
#                         'securite_id': int(k.get("installation_starlink/analyse_site/securite_id", 0)),
#                         'acces_dispose_id': int(k.get("installation_starlink/verification/acces_dispose_id", 0)),
                        
#                         'province_id_id': int(k.get("installation_starlink/info_general/province_id", 0)),
#                         'commune_id_id': int(k.get("installation_starlink/info_general/commune_id", 0)),
#                         'zone_id_id': int(k.get("installation_starlink/info_general/zone_id", 0)),
#                         'colline_id_id': int(k.get("installation_starlink/info_general/colline_id", 0)),
#                         'emplacement_id_id': int(k.get("installation_starlink/analyse_site/emplacement_id", 0)),
#                         'obtacle_trouve_id_id': int(k.get("installation_starlink/analyse_site/obstacletrouve_id", 0)),
#                         'travaux_id_id': int(k.get("installation_starlink/analyse_site/traveaux_id", 0)),
#                         'raison_migration_starlink_id_id': int(k.get("installation_starlink/verification/migre_starlink_id", 0)),
#                         'technologie_utilise_id_id': int(k.get("installation_starlink/verification/technologie_utilise", 0)),
                        
#                         'autre_visibilite': k.get("installation_starlink/analyse_site/autre_visibilite", ""),
#                         'autre_emplacement': k.get("installation_starlink/analyse_site/autre_emplacement", ""),
#                         'autre_obtacle': k.get("installation_starlink/analyse_site/autre_obtacle", ""),
#                         'source_alimentaire': k.get("installation_starlink/analyse_site/source_alimentation", ""),
#                         'autre_securite': k.get("installation_starlink/analyse_site/autre_securite", ""),
#                         'autre_travaux': k.get("installation_starlink/analyse_site/autre_travaux", ""),
#                         'autre_technologie_utiliser': k.get("installation_starlink/verification/autre_technologie", ""),
#                         'bande_passante': k.get("installation_starlink/verification/bande_passante", ""),
#                         'autre_migre_starlink': k.get("installation_starlink/verification/autre_migre_starlink", ""),
#                         'autre_chemin_cable': k.get("installation_starlink/analyse_site/autre_chemin_cable", ""),
#                         'observation': k.get("installation_starlink/besoin_connectivite/observabilite", ""),
                        
#                         'hauteur_approximative': int(k.get("installation_starlink/analyse_site/auteur_approximite", 0)),
#                         'presence_animaux': int(k.get("installation_starlink/besoin_connectivite/presence_animaux", 0)),
#                         'incident': int(k.get("installation_starlink/besoin_connectivite/incident_id", 0)),
#                         'connexion_actuel': int(k.get("installation_starlink/verification/connexion_actuel", 0)),
#                         'reseau_wifi': int(k.get("installation_starlink/besoin_connectivite/reseau_wifi", 0)),
#                         'chemin_cable': int(k.get("installation_starlink/analyse_site/chemin_site", 0)),
#                         'nombre_appareil': float(k.get("installation_starlink/besoin_connectivite/nombre_appareil", 0)),
                        
#                         'deviceid': k.get("deviceid", ""),
#                         'reference_commande': k.get("installation_starlink/besoin_connectivite/reference_commande", ""),
#                         'animal': k.get("installation_starlink/besoin_connectivite/autre_animaux", ""),
#                         'incident_description': k.get("installation_starlink/besoin_connectivite/preciser_incident", ""),
                        
#                         'id_json': record,
#                     }
                    
#                     # Gestion signature globale (si existe)
#                     path_signature = k.get("installation_starlink/techniciens/signature_technicien", "")
#                     if path_signature:
#                         data["signature_technicien"] = path_signature
                        
#                     survey = starlink_survey.objects.create(**data)
                    
#                     # Marquer comme traité
#                     record.traite = True
#                     record.save()
                    
#                     # ==========================================
#                     # TECHNICIENS - AVEC SIGNATURES CORRIGÉES
#                     # ==========================================
#                     installation_starlink_techniciens_data = k.get("installation_starlink/techniciens", [])
                    
#                     for item in installation_starlink_techniciens_data:
#                         tech_data = {
#                             "survey_id": survey,
#                             "id_technicien": int(item.get("installation_starlink/techniciens/technicien_affecte")) if item.get("installation_starlink/techniciens/technicien_affecte") else None,
#                             "autre_technicien": item.get("installation_starlink/techniciens/autre_technicien", ""),
#                         }
                        
#                         # Gérer la signature du technicien
#                         signature_path = item.get("installation_starlink/techniciens/signature_technicien", "")
                        
#                         # Trouver l'attachment correspondant dans _attachments
#                         attachments = k.get("_attachments", [])
#                         signature_file = None
                        
#                         for att in attachments:
#                             if signature_path in att.get('filename', ''):
#                                 signature_file, _ = download_attachment(att, attachment_type="signature")
#                                 break
                        
#                         if signature_file:
#                             tech_data["signature"] = signature_file
                        
#                         starlink_survey_techniciens.objects.create(**tech_data)
                    
#                     # ==========================================
#                     # UTILISATION PRÉVUE
#                     # ==========================================
#                     raw_value = k.get("installation_starlink/besoin_connectivite/utilisation_prive", "")
#                     values = parse_space_separated_values(raw_value)

#                     for item in values:
#                         try:
#                             starlink_survey_utilisation_prevue.objects.create(
#                                 survey_id=survey,
#                                 utilisation_prevue_id=item
#                             )
#                         except Exception as e:
#                             print(f"❌ Erreur création utilisation_prevue {item}: {e}")
                    
#                     # ==========================================
#                     # IMAGES - FILTRÉES ET CORRIGÉES
#                     # ==========================================
#                     image_list = k.get("_attachments", [])
                    
#                     for image in image_list:
#                         question_xpath = image.get('question_xpath', '')
                        
#                         # Skip les signatures (déjà traitées avec techniciens)
#                         if 'signature' in question_xpath.lower():
#                             continue
                        
#                         # Ne garder que les photos de site
#                         if 'image' not in question_xpath.lower():
#                             continue
                        
#                         # Télécharger l'image
#                         image_content, basename = download_attachment(image, attachment_type="photo")
                        
#                         if image_content:
#                             try:
#                                 starlink_survey_images.objects.create(
#                                     survey_id=survey,
#                                     photo_site=image_content
#                                 )
#                                 print(f"✅ Image sauvegardée: {basename}")
#                             except Exception as e:
#                                 print(f"❌ Erreur DB image {basename}: {e}")
#                         else:
#                             print(f"⚠️ Échec téléchargement: {image.get('filename', 'unknown')}")
                    
#                     results.append({
#                         "survey_id": survey.survey_id,
#                         "json_id": record.id_json,
#                         "status": record.traite,
#                         "nom_client": survey.nom_client,
#                         "status": "success"
#                     })
                    
#             except Exception as e:
#                 error_details = traceback.format_exc()
#                 results.append({
#                     "json_id": getattr(record, 'id_json', 'unknown'),
#                     "status": "error",
#                     "error": str(e),
#                     "traceback": error_details
#                 })
#                 continue
        
#         return Response({
#             "message": "Traitement terminé",
#             "total": len(starlink_survey_json_),
#             "results": results
#         }, status=status.HTTP_200_OK)
        
#     except Exception as e:
#         return Response({
#             "message": "Erreur lors du traitement.",
#             "error": str(e),
#             "traceback": traceback.format_exc()
#         }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
# #=======================================================================================
# #=======================================================================================



def parse_space_separated_values(value):
    """Convertit '1 5 8' → [1, 5, 8]"""
    if not value:
        return []
    
    if isinstance(value, list):
        return [int(x) for x in value if str(x).isdigit()]
    
    if isinstance(value, str):
        return [int(x) for x in value.split() if x.strip().isdigit()]
    
    return []


def extract_time(datetime_str):
    """Extrait l'heure au format HH:MM:SS depuis un datetime ISO 8601"""
    if not datetime_str:
        return None
    try:
        datetime_str = datetime_str.strip().replace('\xa0', '')
        dt = datetime.fromisoformat(datetime_str)
        return dt.strftime('%H:%M:%S')
    except (ValueError, AttributeError):
        return None


def download_attachment(attachment_data, attachment_type="photo"):
    """
    Télécharge une pièce jointe depuis KoboToolbox
    Retourne (ContentFile, basename) ou (None, None)
    """
    # Choisir la bonne URL selon le type
    if attachment_type == "signature":
        url_key = 'download_url'  # URL originale pour signatures
    else:
        url_key = 'download_medium_url'  # Medium pour photos
    
    image_url = attachment_data.get(url_key) or attachment_data.get('download_url')
    
    if not image_url:
        return None, None
    
    # Nettoyer l'URL (espace final dans votre JSON)
    image_url = image_url.strip()
    
    try:
        response = get(image_url, timeout=100)
        response.raise_for_status()
        
        # Extraire le vrai nom de fichier
        full_filename = attachment_data.get('filename', 'image.jpg')
        basename = os.path.basename(full_filename)
        
        content = ContentFile(response.content, name=basename)
        return content, basename
        
    except Exception as e:
        print(f"❌ Erreur téléchargement {image_url}: {e}")
        return None, None



#================================================================================================================
#================================================================================================================
@api_view(['GET'])
@permission_classes([AllowAny])
def traitement_starlink_survey_auto(request):
    try:
        records_to_process = starlink_survey_json.objects.filter(traite=False)
        
        if not records_to_process.exists():
            return Response({
                "message": "Aucun enregistrement non traité trouvé.",
                "count": 0
            }, status=status.HTTP_200_OK)

        results = []
        processed_ids = []
        
        for record in records_to_process:
            try:
                with transaction.atomic():
                    # Parser le JSON
                    data_json_raw = record.data_json
                    
                    if isinstance(data_json_raw, str):
                        x = json.loads(data_json_raw)
                    else:
                        x = data_json_raw
                    
                    if isinstance(x, str):
                        k = json.loads(x)
                    else:
                        k = x
                    
                    # GPS
                    ma_list = k.get("_geolocation", [])
                    attachments = k.get('_attachments', [])
                    
                    # DEBUG : Afficher tous les attachments pour vérification
                    print(f"📎 Total attachments pour record {record.id_json}: {len(attachments)}")
                    for idx, att in enumerate(attachments):
                        print(f"  [{idx}] xpath: {att.get('question_xpath', 'N/A')} | filename: {att.get('media_file_basename', 'N/A')}")
                    
                    # ==========================================
                    # MAPPING DES DONNÉES PRINCIPALES (inchangé)
                    # ==========================================
                    data = {
                        'heure_arrive': extract_time(k.get("installation_starlink/info_general/heure_arrive", "")),
                        'heure_debut': extract_time(k.get("installation_starlink/info_general/heure_debut_installation", "")),
                        'heure_fin': extract_time(k.get("installation_starlink/info_general/heure_fin_installation", "")),
                        'heure_depart': extract_time(k.get("installation_starlink/info_general/heure_depart", "")),
                        'date_survey': k.get("installation_starlink/info_general/date_installation", ""),
                        
                        'nom_client': k.get("installation_starlink/info_general/nom_client", ""),
                        'site': k.get("installation_starlink/info_general/site", ""),
                        'adresse_site': k.get("installation_starlink/info_general/adresse_site", ""),
                        'personne_contact': k.get("installation_starlink/info_general/personne_contact_nom", ""),
                        'telephone': k.get("installation_starlink/info_general/telephone", ""),
                        'adresse_email': k.get("installation_starlink/info_general/adressemail", ""),
                        
                        "latitude": ma_list[0] if len(ma_list) > 0 else -1,
                        "longitude": ma_list[1] if len(ma_list) > 1 else -1,
                        
                        'province_id_id': int(k.get("installation_starlink/info_general/province_id")) if k.get("installation_starlink/info_general/province_id") else None,
                        'commune_id_id': int(k.get("installation_starlink/info_general/commune_id")) if k.get("installation_starlink/info_general/commune_id") else None,
                        'zone_id_id': int(k.get("installation_starlink/info_general/zone_id")) if k.get("installation_starlink/info_general/zone_id") else None,
                        'colline_id_id': int(k.get("installation_starlink/info_general/colline_id")) if k.get("installation_starlink/info_general/colline_id") else None,
                        
                        'visibilite_id': int(k.get("installation_starlink/analyse_site/visibilite_id")) if k.get("installation_starlink/analyse_site/visibilite_id") else None,
                        'emplacement_id_id': int(k.get("installation_starlink/analyse_site/emplacement_id")) if k.get("installation_starlink/analyse_site/emplacement_id") else None,
                        'obtacle_trouve_id_id': int(k.get("installation_starlink/analyse_site/obstacle_id")) if k.get("installation_starlink/analyse_site/obstacle_id") else None,
                        'securite_id': int(k.get("installation_starlink/analyse_site/securite_id")) if k.get("installation_starlink/analyse_site/securite_id") else None,
                        'travaux_id_id': int(k.get("installation_starlink/analyse_site/traveaux_id")) if k.get("installation_starlink/analyse_site/traveaux_id") else None,
                        'chemin_cable': int(k.get("installation_starlink/analyse_site/chemin_site")) if k.get("installation_starlink/analyse_site/chemin_site") else None,
                        
                        'acces_dispose_id': int(k.get("installation_starlink/verification/acces_dispose_id")) if k.get("installation_starlink/verification/acces_dispose_id") else None,
                        'raison_migration_starlink_id_id': int(k.get("installation_starlink/verification/migre_starlink_id")) if k.get("installation_starlink/verification/migre_starlink_id") else None,
                        'technologie_utilise_id_id': int(k.get("installation_starlink/verification/technologie_utilise")) if k.get("installation_starlink/verification/technologie_utilise") else None,
                        
                        'autre_visibilite': k.get("installation_starlink/analyse_site/autre_visibilite", ""),
                        'autre_emplacement': k.get("installation_starlink/analyse_site/autre_emplacement", ""),
                        'autre_obtacle': k.get("installation_starlink/analyse_site/autre_obstacle", ""),
                        'source_alimentaire': k.get("installation_starlink/analyse_site/source_alimentation", ""),
                        'autre_securite': k.get("installation_starlink/analyse_site/autre_securite", ""),
                        'autre_travaux': k.get("installation_starlink/analyse_site/autre_travaux", ""),
                        'autre_technologie_utiliser': k.get("installation_starlink/verification/autre_technologie", ""),
                        'bande_passante': k.get("installation_starlink/verification/bande_passante", ""),
                        'autre_migre_starlink': k.get("installation_starlink/verification/autre_migre_starlink", ""),
                        'autre_chemin_cable': k.get("installation_starlink/analyse_site/autre_chemin_cable", ""),
                        'observation': k.get("installation_starlink/besoin_connectivite/observabilite", ""),
                        
                        'hauteur_approximative': int(k.get("installation_starlink/analyse_site/auteur_approximite", 0)) or None,
                        'presence_animaux': int(k.get("installation_starlink/besoin_connectivite/presence_animaux", 0)) or None,
                        'incident': int(k.get("installation_starlink/besoin_connectivite/incident_id", 0)) or None,
                        'connexion_actuel': int(k.get("installation_starlink/verification/connexion_actuel", 0)) or None,
                        'reseau_wifi': int(k.get("installation_starlink/besoin_connectivite/reseau_wifi", 0)) or None,
                        'nombre_appareil': float(k.get("installation_starlink/besoin_connectivite/nombre_appareil", 0)) or 0,
                        
                        'deviceid': k.get("deviceid", ""),
                        'reference_commande': k.get("installation_starlink/besoin_connectivite/reference_commande", "").strip(),
                        'animal': k.get("installation_starlink/besoin_connectivite/autre_animaux", ""),
                        'incident_description': k.get("installation_starlink/besoin_connectivite/preciser_incident", ""),
                        
                        'id_json_id': record.id_json,
                    }
                    
                    # ==========================================
                    # SIGNATURE GLOBALE (besoin_connectivite)
                    # ==========================================
                    signature_content = None
                    for attachment in attachments:
                        if attachment.get('is_deleted', False):
                            continue
                        if attachment.get('question_xpath', '') == "installation_starlink/besoin_connectivite/signature":
                            # CORRECTION : strip() pour enlever l'espace final dans l'URL
                            download_url = attachment.get('download_url', '').strip()
                            if download_url:
                                try:
                                    response = get(download_url, timeout=30)
                                    if response.status_code == 200:
                                        filename = os.path.basename(attachment.get('filename', 'signature.jpg'))
                                        signature_content = ContentFile(response.content, name=filename)
                                        print(f"✅ Signature globale téléchargée: {filename}")
                                except Exception as e:
                                    print(f"⚠️ Erreur téléchargement signature: {e}")
                            break
                    
                    data['path_signature'] = signature_content

                    # Créer l'enregistrement principal
                    survey = starlink_survey.objects.create(**data)
                    
                    # ==========================================
                    # TECHNICIENS AVEC SIGNATURES
                    # ==========================================
                    techniciens_data = k.get("installation_starlink/techniciens", [])
                    
                    for index, item in enumerate(techniciens_data, start=1):
                        tech_id = item.get("installation_starlink/techniciens/technicien_affecte")
                        
                        tech_data = {
                            "survey_id": survey,
                            "id_technicien": int(tech_id) if tech_id and str(tech_id).isdigit() and int(tech_id) > 0 else None,
                            "autre_technicien": item.get("installation_starlink/techniciens/autre_technicien", ""),
                        }
                        
                        # Trouver la signature correspondant à ce technicien [index]
                        signature_tech_content = None
                        xpath_recherche = f"installation_starlink/techniciens[{index}]/signature_technicien"
                        
                        for attachment in attachments:
                            if attachment.get('is_deleted', False):
                                continue
                            if attachment.get('question_xpath', '') == xpath_recherche:
                                download_url = attachment.get('download_url', '').strip()
                                if download_url:
                                    try:
                                        response = get(download_url, timeout=30)
                                        if response.status_code == 200:
                                            filename = os.path.basename(attachment.get('filename', f'signature_tech_{index}.jpg'))
                                            signature_tech_content = ContentFile(response.content, name=filename)
                                            print(f"✅ Signature tech [{index}] téléchargée: {filename}")
                                    except Exception as e:
                                        print(f"⚠️ Erreur téléchargement signature tech [{index}]: {e}")
                                break
                        
                        if signature_tech_content:
                            tech_data['signature'] = signature_tech_content
                        
                        starlink_survey_techniciens.objects.create(**tech_data)
                    
                    # ==========================================
                    # UTILISATION PRÉVUE
                    # ==========================================
                    raw_value = k.get("installation_starlink/besoin_connectivite/utilisation_prive", "")
                    values = parse_space_separated_values(raw_value)

                    for util_id in values:
                        try:
                            starlink_survey_utilisation_prevue.objects.create(
                                survey_id=survey,
                                utilisation_prevue_id=util_id
                            )
                        except Exception as e:
                            print(f"❌ Erreur création utilisation_prevue {util_id}: {e}")
                    
                    # ==========================================
                    # IMAGES DU SITE - CORRECTION COMPLÈTE
                    # ==========================================
                    image_count = 0
                    
                    for attachment in attachments:
                        # Ignorer les pièces jointes supprimées
                        if attachment.get('is_deleted', False):
                            continue
                            
                        question_xpath = attachment.get('question_xpath', '')
                        
                        # CORRECTION : Pattern plus robuste pour matcher les images de site
                        # Formats possibles: image[1]/image[1]_site, image[2]/image[2]_site, etc.
                        # OU image/image_site (sans index)
                        is_image_site = (
                            question_xpath and 
                            'image' in question_xpath and 
                            '_site' in question_xpath and
                            'signature' not in question_xpath.lower() and
                            'technicien' not in question_xpath.lower()
                        )
                        
                        if is_image_site:
                            # CORRECTION : Utiliser .strip() pour enlever l'espace final !
                            download_url = attachment.get('download_url', '').strip()
                            
                            if not download_url:
                                print(f"⚠️ Pas d'URL pour {question_xpath}")
                                continue
                            
                            print(f"📥 Téléchargement image: {question_xpath} | URL: {download_url[:60]}...")
                            
                            try:
                                response = get(download_url, timeout=30)
                                
                                if response.status_code == 200:
                                    # Utiliser media_file_basename ou extraire du filename
                                    filename = attachment.get('media_file_basename') or os.path.basename(attachment.get('filename', f'photo_{image_count}.jpg'))
                                    image_content = ContentFile(response.content, name=filename)
                                    
                                    starlink_survey_images.objects.create(
                                        survey_id=survey,
                                        photo_site=image_content
                                    )
                                    image_count += 1
                                    print(f"✅ Image #{image_count} sauvegardée: {filename}")
                                else:
                                    print(f"❌ HTTP {response.status_code} pour {question_xpath}")
                                    
                            except Exception as e:
                                print(f"❌ Erreur téléchargement image {question_xpath}: {e}")
                    
                    print(f"📊 Total images sauvegardées: {image_count}")
                    
                    # ==========================================
                    # MARQUER COMME TRAITÉ
                    # ==========================================
                    record.traite = True
                    record.save(update_fields=['traite'])
                    processed_ids.append(record.id_json)
                    
                    results.append({
                        "survey_id": survey.survey_id,
                        "json_id": record.id_json,
                        "traite": True,
                        "nom_client": survey.nom_client,
                        "images_count": image_count,
                        "techniciens_count": len(techniciens_data),
                        "status": "success"
                    })
                    
            except Exception as e:
                error_details = traceback.format_exc()
                results.append({
                    "json_id": getattr(record, 'id_json', 'unknown'),
                    "status": "error",
                    "error": str(e),
                    "traceback": error_details[:1000]
                })
                continue
        
        return Response({
            "message": "Traitement terminé",
            "total": len(records_to_process),
            "processed": len(processed_ids),
            "results": results
        }, status=status.HTTP_200_OK)
        
    except Exception as e:
        return Response({
            "message": "Erreur lors du traitement.",
            "error": str(e),
            "traceback": traceback.format_exc()
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
#================================================================================================================



# @api_view(['GET'])
# @permission_classes([AllowAny])
# def traitement_starlink_survey_auto(request):
    try:
        # Récupérer les IDs des enregistrements non traités
        records_to_process = starlink_survey_json.objects.filter(traite=False)
        
        if not records_to_process.exists():
            return Response({
                "message": "Aucun enregistrement non traité trouvé.",
                "count": 0
            }, status=status.HTTP_200_OK)

        results = []
        processed_ids = []
        
        for record in records_to_process:
            try:
                with transaction.atomic():
                    # Parser le JSON (gestion double encodage)
                    data_json_raw = record.data_json
                    
                    if isinstance(data_json_raw, str):
                        x = json.loads(data_json_raw)
                    else:
                        x = data_json_raw
                    
                    if isinstance(x, str):
                        k = json.loads(x)
                    else:
                        k = x
                    
                    # GPS
                    ma_list = k.get("_geolocation", [])
                    
                    # ==========================================
                    # MAPPING CORRIGÉ DES DONNÉES
                    # ==========================================
                    data = {
                        # Heures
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
                        
                        # IDs des tables de référence (CORRECTION: enlever les doubles _id)
                        'province_id_id': int(k.get("installation_starlink/info_general/province_id")) if k.get("installation_starlink/info_general/province_id") else None,
                        'commune_id_id': int(k.get("installation_starlink/info_general/commune_id")) if k.get("installation_starlink/info_general/commune_id") else None,
                        'zone_id_id': int(k.get("installation_starlink/info_general/zone_id")) if k.get("installation_starlink/info_general/zone_id") else None,
                        'colline_id_id': int(k.get("installation_starlink/info_general/colline_id")) if k.get("installation_starlink/info_general/colline_id") else None,
                        
                        # Analyse site
                        'visibilite_id': int(k.get("installation_starlink/analyse_site/visibilite_id")) if k.get("installation_starlink/analyse_site/visibilite_id") else None,
                        'emplacement_id_id': int(k.get("installation_starlink/analyse_site/emplacement_id")) if k.get("installation_starlink/analyse_site/emplacement_id") else None,
                        'obtacle_trouve_id_id': int(k.get("installation_starlink/analyse_site/obstacle_id")) if k.get("installation_starlink/analyse_site/obstacle_id") else None,  # CORRECTION: obtacle -> obstacle
                        'securite_id': int(k.get("installation_starlink/analyse_site/securite_id")) if k.get("installation_starlink/analyse_site/securite_id") else None,
                        'travaux_id_id': int(k.get("installation_starlink/analyse_site/traveaux_id")) if k.get("installation_starlink/analyse_site/traveaux_id") else None,  # CORRECTION: traveaux_id
                        'chemin_cable': int(k.get("installation_starlink/analyse_site/chemin_site")) if k.get("installation_starlink/analyse_site/chemin_site") else None,
                        
                        # Vérification
                        'acces_dispose_id': int(k.get("installation_starlink/verification/acces_dispose_id")) if k.get("installation_starlink/verification/acces_dispose_id") else None,
                        'raison_migration_starlink_id_id': int(k.get("installation_starlink/verification/migre_starlink_id")) if k.get("installation_starlink/verification/migre_starlink_id") else None,
                        'technologie_utilise_id_id': int(k.get("installation_starlink/verification/technologie_utilise")) if k.get("installation_starlink/verification/technologie_utilise") else None,
                        
                        # Champs texte
                        'autre_visibilite': k.get("installation_starlink/analyse_site/autre_visibilite", ""),
                        'autre_emplacement': k.get("installation_starlink/analyse_site/autre_emplacement", ""),
                        'autre_obtacle': k.get("installation_starlink/analyse_site/autre_obstacle", ""),  # CORRECTION: obtacle -> obstacle
                        'source_alimentaire': k.get("installation_starlink/analyse_site/source_alimentation", ""),
                        'autre_securite': k.get("installation_starlink/analyse_site/autre_securite", ""),
                        'autre_travaux': k.get("installation_starlink/analyse_site/autre_travaux", ""),
                        'autre_technologie_utiliser': k.get("installation_starlink/verification/autre_technologie", ""),
                        'bande_passante': k.get("installation_starlink/verification/bande_passante", ""),
                        'autre_migre_starlink': k.get("installation_starlink/verification/autre_migre_starlink", ""),
                        'autre_chemin_cable': k.get("installation_starlink/analyse_site/autre_chemin_cable", ""),
                        'observation': k.get("installation_starlink/besoin_connectivite/observabilite", ""),
                        
                        # Autres champs
                        'hauteur_approximative': int(k.get("installation_starlink/analyse_site/auteur_approximite", 0)) or None,
                        'presence_animaux': int(k.get("installation_starlink/besoin_connectivite/presence_animaux", 0)) or None,
                        'incident': int(k.get("installation_starlink/besoin_connectivite/incident_id", 0)) or None,
                        'connexion_actuel': int(k.get("installation_starlink/verification/connexion_actuel", 0)) or None,
                        'reseau_wifi': int(k.get("installation_starlink/besoin_connectivite/reseau_wifi", 0)) or None,
                        'nombre_appareil': float(k.get("installation_starlink/besoin_connectivite/nombre_appareil", 0)) or 0,
                        
                        # Métadonnées
                        'deviceid': k.get("deviceid", ""),
                        'reference_commande': k.get("installation_starlink/besoin_connectivite/reference_commande", "").strip(),
                        'animal': k.get("installation_starlink/besoin_connectivite/autre_animaux", ""),
                        'incident_description': k.get("installation_starlink/besoin_connectivite/preciser_incident", ""),
                        
                        # CORRECTION: id_json doit être l'ID, pas l'objet
                        'id_json_id': record.id_json,
                    }
                    
                    attachments = k['_attachments']
                    download_url_signature_besoin_connectivite=""
                    for att in attachments:
                        if  att.get('question_xpath', '') == "installation_starlink/besoin_connectivite/signature":
                            download_url_signature_besoin_connectivite=att.get('download_url', '').strip()
                            break
                           
                    response = get(download_url_signature_besoin_connectivite)

                    if response.status_code == 200:     
                        image_content = ContentFile(response.content, name=att['filename'])
                        image_uploaded = True
                        
                    else:
                        image_content = None
                        image_uploaded = False
                        
                    data['path_signature']=image_content    

                    # Créer l'enregistrement principal
                    survey = starlink_survey.objects.create(**data)
                    
                    # ==========================================
                    # TECHNICIENS - CORRIGÉ
                    # ==========================================
                    techniciens_data = k.get("installation_starlink/techniciens", [])
                    i=0
                    for item in techniciens_data:
                        i+=1
                        tech_id = item.get("installation_starlink/techniciens/technicien_affecte")
                        
                        tech_data = {
                            "survey_id": survey,  # CORRECTION: survey_id -> survey (ou survey_id selon votre modèle)
                            "id_technicien": int(tech_id) if tech_id and str(tech_id).isdigit() and int(tech_id) > 0 else None,
                            "autre_technicien": item.get("installation_starlink/techniciens/autre_technicien", ""),
                        }
                        
                        # Gérer la signature du technicien
                        download_url_signature_technicien=""
                        for att in attachments:
                            if  att.get('question_xpath', '') == f"installation_starlink/techniciens[{i}]/signature_technicien":
                                download_url_signature_technicien=att.get('download_url', '').strip()
                                break
                            
                        response = get(download_url_signature_technicien)

                        if response.status_code == 200:     
                            image_content = ContentFile(response.content, name=att['filename'])
                            image_uploaded = True
                            
                        else:
                            image_content = None
                            image_uploaded = False
                            
                        data['signature']=image_content 
                        
                        
                        starlink_survey_techniciens.objects.create(**tech_data)
                    
                    # ==========================================
                    # UTILISATION PRÉVUE - CORRIGÉ
                    # ==========================================
                    raw_value = k.get("installation_starlink/besoin_connectivite/utilisation_prive", "")
                    values = parse_space_separated_values(raw_value)

                    for util_id in values:
                        try:
                            starlink_survey_utilisation_prevue.objects.create(
                                survey_id=survey,  # Passe l'objet survey (la FK est nommée survey_id)
                                utilisation_prevue_id=util_id  # Le champ s'appelle bien utilisation_prevue_id
                            )
                        except Exception as e:
                            print(f"❌ Erreur création utilisation_prevue {util_id}: {e}")
                    
                    # ==========================================
                    # IMAGES - CORRIGÉ
                    # ==========================================
                    download_url_starlink_survey_images=""
                    y=0
                    for att in attachments:
                        y+=1
                        if  att.get('question_xpath', '') == f"image[{y}]/image[{y}]_site":
                            download_url_starlink_survey_images=att.get('download_url', '').strip()
                            break
                        
                        response = get(download_url_starlink_survey_images)

                        if response.status_code == 200:     
                            image_content = ContentFile(response.content, name=att['filename'])
                            image_uploaded = True
                            
                        else:
                            image_content = None
                            image_uploaded = False
                            
                      
                        
                        if image_content:
                            try:
                                starlink_survey_images.objects.create(
                                    survey_id=survey,  # CORRECTION: survey_id -> survey
                                    photo_site=image_content
                                )
                                print(f"✅ Image sauvegardée: {att['filename']}")
                            except Exception as e:
                                print(f"❌ Erreur DB image {att['filename']}: {e}")
                    
                    # ==========================================
                    # MARQUER COMME TRAITÉ - CORRECTION IMPORTANTE
                    # ==========================================
                    record.traite = True
                    record.save(update_fields=['traite'])  # Force la mise à jour
                    processed_ids.append(record.id_json)
                    
                    results.append({
                        "survey_id": survey.survey_id,
                        "json_id": record.id_json,
                        "traite": True,
                        "nom_client": survey.nom_client,
                        "status": "success"
                    })
                    
            except Exception as e:
                error_details = traceback.format_exc()
                results.append({
                    "json_id": getattr(record, 'id_json', 'unknown'),
                    "status": "error",
                    "error": str(e),
                    "traceback": error_details
                })
                # Ne pas marquer comme traité en cas d'erreur
                continue
        
        return Response({
            "message": "Traitement terminé",
            "total": len(records_to_process),
            "processed": len(processed_ids),
            "results": results
        }, status=status.HTTP_200_OK)
        
    except Exception as e:
        return Response({
            "message": "Erreur lors du traitement.",
            "error": str(e),
            "traceback": traceback.format_exc()
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)