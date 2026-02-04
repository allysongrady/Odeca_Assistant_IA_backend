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
        
        for record in starlink_survey_json_:
            try:
                with transaction.atomic():
                    # Parser le JSON - Gérer les deux cas (string ou dict)
                    data_json_raw = record.data_json
                    
                    if isinstance(data_json_raw, str):
                        k = json.loads(data_json_raw)
                    elif isinstance(data_json_raw, dict):
                        k = data_json_raw
                    else:
                        raise ValueError(f"Type de data_json non supporté: {type(data_json_raw)}")
                    
                    # Vérifier que k est bien un dict
                    if not isinstance(k, dict):
                        raise ValueError(f"Après parsing, k n'est pas un dict: {type(k)}")
                    
                    # Extraire les données GPS
                    gps_str = k.get("installation_starlink/info_general/gps", "")
                    latitude, longitude = extract_gps(gps_str)
                    
                    # Mapper les données du JSON vers le modèle
                    data = {
                        # Dates et heures
                        'date_survey': parse_date(k.get("today")),
                        'heure_arrive': parse_time(k.get("installation_starlink/info_general/heure_arrive")),
                        'heure_debut': parse_time(k.get("installation_starlink/info_general/heure_debut_installation")),
                        'heure_fin': parse_time(k.get("installation_starlink/info_general/heure_fin_installation")),
                        'heure_depart': parse_time(k.get("installation_starlink/info_general/heure_depart")),
                        
                        # Informations client
                        'nom_client': k.get("installation_starlink/info_general/nom_client"),
                        'site': k.get("installation_starlink/info_general/site"),
                        'adresse_site': k.get("installation_starlink/info_general/adresse_site"),
                        'personne_contact': k.get("installation_starlink/info_general/personne_contact_nom"),
                        'telephone': k.get("installation_starlink/info_general/telephone"),
                        'adresse_email': k.get("installation_starlink/info_general/adressemail"),
                        
                        # Coordonnées GPS
                        'latitude': latitude,
                        'longitude': longitude,
                        
                        # IDs relationnels (entiers)
                        'visibilite_id': parse_int(k.get("installation_starlink/analyse_site/visibilite_id")),
                        'travail_id': parse_int(k.get("installation_starlink/analyse_site/travail_id")),
                        'obtacle_id': parse_int(k.get("installation_starlink/analyse_site/obstacle_id")),
                        'securite_id': parse_int(k.get("installation_starlink/analyse_site/securite_id")),
                        'acces_dispose_id': parse_int(k.get("installation_starlink/verification/acces_dispose_id")),
                        
                        # Clés étrangères (IDs à convertir en objets)
                        'province_id_id': parse_int(k.get("installation_starlink/info_general/province_id")),
                        'commune_id_id': parse_int(k.get("installation_starlink/info_general/commune_id")),
                        'zone_id_id': parse_int(k.get("installation_starlink/info_general/zone_id")),
                        'colline_id_id': parse_int(k.get("installation_starlink/info_general/colline_id")),
                        'emplacement_id_id': parse_int(k.get("installation_starlink/analyse_site/emplacement_id")),
                        'obtacle_trouve_id_id': parse_int(k.get("installation_starlink/analyse_site/obstacletrouve_id")),
                        'travaux_id_id': parse_int(k.get("installation_starlink/analyse_site/traveaux_id")),
                        'raison_migration_starlink_id_id': parse_int(k.get("installation_starlink/verification/migre_starlink_id")),
                        'technologie_utilise_id_id': parse_int(k.get("installation_starlink/verification/technologie_utilise")),
                        
                        # Champs texte/autres
                        'autre_visibilite': k.get("installation_starlink/analyse_site/autre_visibilite"),
                        'autre_emplacement': k.get("installation_starlink/analyse_site/autre_emplacement"),
                        'autre_obtacle': k.get("installation_starlink/analyse_site/autre_obtacle"),
                        'source_alimentaire': k.get("installation_starlink/analyse_site/source_alimentation"),
                        'autre_securite': k.get("installation_starlink/analyse_site/autre_securite"),
                        'autre_travaux': k.get("installation_starlink/analyse_site/autre_travaux"),
                        'autre_technologie_utiliser': k.get("installation_starlink/verification/autre_technologie"),
                        'bande_passante': k.get("installation_starlink/verification/bande_passante"),
                        'autre_migre_starlink': k.get("installation_starlink/verification/autre_migre_starlink"),
                        'autre_chemin_cable': k.get("installation_starlink/analyse_site/autre_chemin_cable"),
                        'observation': k.get("installation_starlink/besoin_connectivite/observabilite"),
                        
                        # Petits entiers
                        'hauteur_approximative': parse_int(k.get("installation_starlink/analyse_site/auteur_approximite")),
                        'presence_animaux': parse_int(k.get("installation_starlink/besoin_connectivite/presence_animaux")),
                        'incident': parse_int(k.get("installation_starlink/besoin_connectivite/incident_id")),
                        'connexion_actuel': parse_int(k.get("installation_starlink/verification/connexion_actuel")),
                        'reseau_wifi': parse_int(k.get("installation_starlink/besoin_connectivite/reseau_wifi")),
                        'chemin_cable': parse_int(k.get("installation_starlink/analyse_site/chemin_site")),
                        'nombre_appareil': parse_int(k.get("installation_starlink/besoin_connectivite/nombre_appareil")),
                        
                        # Device et référence
                        'deviceid': k.get("deviceid"),
                        'reference_commande': k.get("installation_starlink/besoin_connectivite/reference_commande"),
                        'animal': k.get("installation_starlink/besoin_connectivite/autre_animaux"),
                        'incident_description': k.get("installation_starlink/besoin_connectivite/preciser_incident"),
                        
                        # Lien vers le JSON source - Utiliser record.id (clé primaire)
                        'id_json': record,  # Passe l'objet directement, Django gérera l'ID
                    }
                    
                    # Créer l'instance du modèle
                    survey = starlink_survey.objects.create(**data)
                    
                    # Marquer comme traité
                    record.traite = True
                    record.save()
                    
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
                    "traceback": error_details  # Pour débogage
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