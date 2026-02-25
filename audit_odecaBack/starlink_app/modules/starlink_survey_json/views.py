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
        response = get(image_url, timeout=30)
        response.raise_for_status()
        
        # Extraire le vrai nom de fichier
        full_filename = attachment_data.get('filename', 'image.jpg')
        basename = os.path.basename(full_filename)
        
        content = ContentFile(response.content, name=basename)
        return content, basename
        
    except Exception as e:
        print(f"❌ Erreur téléchargement {image_url}: {e}")
        return None, None


@api_view(['GET'])
@permission_classes([AllowAny])
def traitement_starlink_survey_auto(request):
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

                    # Créer l'enregistrement principal
                    survey = starlink_survey.objects.create(**data)
                    
                    # ==========================================
                    # TECHNICIENS - CORRIGÉ
                    # ==========================================
                    techniciens_data = k.get("installation_starlink/techniciens", [])
                    
                    for item in techniciens_data:
                        tech_id = item.get("installation_starlink/techniciens/technicien_affecte")
                        
                        tech_data = {
                            "survey_id": survey,  # CORRECTION: survey_id -> survey (ou survey_id selon votre modèle)
                            "id_technicien": int(tech_id) if tech_id and str(tech_id).isdigit() and int(tech_id) > 0 else None,
                            "autre_technicien": item.get("installation_starlink/techniciens/autre_technicien", ""),
                        }
                        
                        # Gérer la signature du technicien
                        signature_path = item.get("installation_starlink/techniciens/signature_technicien", "")
                        
                        if signature_path:
                            attachments = k.get("_attachments", [])
                            for att in attachments:
                                if signature_path in att.get('filename', ''):
                                    signature_file, _ = download_attachment(att, attachment_type="signature")
                                    if signature_file:
                                        tech_data["signature"] = signature_file
                                    break
                        
                        starlink_survey_techniciens.objects.create(**tech_data)
                    
                    # ==========================================
                    # UTILISATION PRÉVUE - CORRIGÉ
                    # ==========================================
                    raw_value = k.get("installation_starlink/besoin_connectivite/utilisation_prive", "")
                    values = parse_space_separated_values(raw_value)

                    for util_id in values:
                        try:
                            starlink_survey_utilisation_prevue.objects.create(
                                survey_id=survey,  # CORRECTION: survey_id -> survey
                                utilisation_prevue_id=util_id
                            )
                        except Exception as e:
                            print(f"❌ Erreur création utilisation_prevue {util_id}: {e}")
                    
                    # ==========================================
                    # IMAGES - CORRIGÉ
                    # ==========================================
                    attachments = k.get("_attachments", [])
                    
                    for att in attachments:
                        question_xpath = att.get('question_xpath', '')
                        
                        # Skip les signatures (déjà traitées avec techniciens)
                        if 'signature' in question_xpath.lower():
                            continue
                        
                        # Ne garder que les photos de site
                        if 'image' not in question_xpath.lower() and 'site' not in question_xpath.lower():
                            continue
                        
                        # Télécharger l'image
                        image_content, basename = download_attachment(att, attachment_type="photo")
                        
                        if image_content:
                            try:
                                starlink_survey_images.objects.create(
                                    survey_id=survey,  # CORRECTION: survey_id -> survey
                                    photo_site=image_content
                                )
                                print(f"✅ Image sauvegardée: {basename}")
                            except Exception as e:
                                print(f"❌ Erreur DB image {basename}: {e}")
                    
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