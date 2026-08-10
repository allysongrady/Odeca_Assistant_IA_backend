from starlink_app.modules.starlink_installation_equipement_kit.models import starlink_installation_equipement_kit
from rest_flex_fields.views import FlexFieldsModelViewSet
from starlink_app.modules.starlink_installation.models import starlink_installation

from cafe_app.utils import CustomPagination

from rest_framework.decorators import api_view, permission_classes
from rest_framework import permissions
import json
from rest_framework.response import Response
from rest_framework import status
from .serialisers import *
from .models import starlink_installation_json

from datetime import datetime
from django.db import transaction
from rest_framework.permissions import AllowAny

# Imports pour la conversion HEIC
import requests
from django.core.files.base import ContentFile
from PIL import Image
from pillow_heif import register_heif_opener
import io
import os



class starlink_installation_jsonAPIView(FlexFieldsModelViewSet):
    queryset = starlink_installation_json.objects.all().order_by('date_insertion')
    serializer_class = Insertstarlink_installation_jsonSerializer
    paggination_class = CustomPagination



@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def starlink_installation_json_insert(request):
    objet_envoye_json = json.dumps(request.data)  # Convertir l'objet JSON en une chaîne JSON valide

    # Assigner un nom à l'objet envoyé sous la clé "JSON"
    data = {"data_json": objet_envoye_json}
    starlink_installation_json = Insertstarlink_installation_jsonSerializer(data=data)
    if starlink_installation_json.is_valid(raise_exception=True):
        starlink_installation_json.save()

        return Response({"message": "Données enregistrées avec succès"}, status=status.HTTP_200_OK)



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

from datetime import datetime, date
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


def extract_datetime(time_str, date_installation=None):
    """
    Convertit une chaîne de temps en datetime complet.
    Si date_installation est fournie, l'utilise, sinon utilise aujourd'hui.
    """
    if not time_str:
        return None

    # Nettoyer les espaces insécables (\xa0) et espaces normaux
    time_str = time_str.replace('\xa0', '').strip()

    # Si c'est déjà un datetime complet
    if 'T' in time_str:
        # Format ISO: 2026-03-04T15:32:00.000+02:00
        try:
            # Supprimer le timezone pour simplifier
            time_str = time_str.split('+')[0].split('.')[0]
            return datetime.strptime(time_str, "%Y-%m-%dT%H:%M:%S")
        except:
            pass

    # Si c'est juste une heure (HH:MM:SS)
    try:
        time_obj = datetime.strptime(time_str, "%H:%M:%S").time()

        # Utiliser la date d'installation ou aujourd'hui
        if date_installation:
            if isinstance(date_installation, str):
                date_obj = datetime.strptime(date_installation, "%Y-%m-%d").date()
            else:
                date_obj = date_installation
        else:
            date_obj = date.today()

        return datetime.combine(date_obj, time_obj)

    except ValueError:
        # Essayer avec minutes seulement (HH:MM)
        try:
            time_obj = datetime.strptime(time_str, "%H:%M").time()

            if date_installation:
                if isinstance(date_installation, str):
                    date_obj = datetime.strptime(date_installation, "%Y-%m-%d").date()
                else:
                    date_obj = date_installation
            else:
                date_obj = date.today()

            return datetime.combine(date_obj, time_obj)
        except ValueError:
            return None

#================================================================================================================
import json
import traceback
import requests

from django.db import transaction
from django.core.files.base import ContentFile
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status

from starlink_app.modules.starlink_installation_image_kit.models import starlink_installation_image_kit
from starlink_app.modules.starlink_installation_technicien.models import starlink_installation_technicien
from starlink_app.modules.starlink_installation_validation_kit.models import starlink_installation_validation_kit
from starlink_app.modules.starlink_installation_raison_instalation_partielle.models import starlink_installation_raison_instalation_partielle

# Enregistrer le support HEIF/HEIC pour PIL
register_heif_opener()

# Token pour l'API KoboToolbox
KOBOTOOLBOX_API_TOKEN = "c47683cf8a349b297282c91e558b41119547368c"


def convert_heic_to_jpeg(image_content, original_filename):
    """
    Convertit une image HEIC en JPEG.

    Args:
        image_content: Le contenu binaire de l'image HEIC
        original_filename: Le nom du fichier original

    Returns:
        ContentFile: Un ContentFile avec l'image convertie en JPEG
    """
    try:
        # Ouvrir l'image HEIC depuis le contenu binaire
        image = Image.open(io.BytesIO(image_content))

        # Convertir en RGB (nécessaire pour JPEG)
        if image.mode != 'RGB':
            image = image.convert('RGB')

        # Créer un buffer pour l'image JPEG
        jpeg_buffer = io.BytesIO()

        # Sauvegarder en JPEG avec qualité 95
        image.save(jpeg_buffer, "JPEG", quality=95)

        # Revenir au début du buffer
        jpeg_buffer.seek(0)

        # Changer l'extension du nom de fichier de .heic à .jpg
        new_filename = os.path.splitext(original_filename)[0] + ".jpg"

        print(
            f"✅ Conversion HEIC → JPEG réussie: "
            f"{original_filename} → {new_filename}"
        )

        return ContentFile(jpeg_buffer.read(), name=new_filename)

    except Exception as e:
        print(f"❌ Erreur lors de la conversion HEIC: {str(e)}")
        return None

def to_boolean(value):
    if value is None:
        return None

    value = str(value).replace('\xa0', '').strip().lower()

    if value in ('1', 'true', 'oui', 'yes'):
        return True

    if value in ('2', '0', 'false', 'non', 'no'):
        return False

    return None

def download_attachment(attachment):
    """
    Télécharge une pièce jointe depuis KoboToolbox.
    Si c'est un fichier HEIC, il est automatiquement converti en JPEG.

    Args:
        attachment: Dictionnaire contenant les informations de la pièce jointe

    Returns:
        ContentFile: Le fichier téléchargé (converti si HEIC)
    """
    try:
        url = attachment.get("download_url")
        filename = attachment.get("filename") or "file.jpg"
        mimetype = attachment.get("mimetype", "")

        if not url:
            return None

        # Authentification pour l'API KoboToolbox
        headers = {
            "Authorization": f"Token {KOBOTOOLBOX_API_TOKEN}"
        }

        response = requests.get(url, headers=headers, timeout=30)

        if response.status_code == 200:
            # Vérifier si c'est une image HEIC
            is_heic = (
                mimetype == "image/heic" or
                filename.lower().endswith('.heic')
            )

            if is_heic:
                print(f"🔄 Image HEIC détectée: {filename}")
                # Convertir HEIC en JPEG
                converted_file = convert_heic_to_jpeg(
                    response.content,
                    filename.split("/")[-1]
                )
                if converted_file:
                    return converted_file
                else:
                    # Si la conversion échoue, retourner None
                    print(
                        f"⚠️ Conversion échouée pour {filename}, "
                        f"fichier ignoré"
                    )
                    return None
            else:
                # Pour les autres types d'images, retourner directement
                return ContentFile(
                    response.content,
                    name=filename.split("/")[-1]
                )

        # Debug : logguer l'erreur
        print(f"Erreur {response.status_code} pour {url}")
        return None
    except Exception as e:
        print(f"Exception dans download_attachment: {str(e)}")
        return None

import json
from json import JSONDecodeError
@api_view(['GET'])
@permission_classes([AllowAny])
def traitement_starlink_installation_auto(request):
    try:
        records_to_process = starlink_installation_json.objects.filter(traite=False).order_by('date_insertion')[:10]

        if not records_to_process.exists():
            return Response({
                "message": "Aucun enregistrement non traité trouvé.",
                "count": 0
            }, status=status.HTTP_200_OK)

        results = []
        processed_ids = []

        for record in records_to_process:
            record_identifier = getattr(record, 'id_json', getattr(record, 'pk', 'unknown'))

            try:
                with transaction.atomic():
                    data_json_raw = record.data_json

                    # DEBUG
                    print(f"DEBUG Record {record_identifier}: {repr(data_json_raw[:100])}")

                    # Cas 1: None ou vide
                    if not data_json_raw:
                        raise ValueError(f"data_json vide pour record {record_identifier}")

                    # Cas 2: Déjà un dict
                    if isinstance(data_json_raw, dict):
                        k = data_json_raw

                    # Cas 3: Chaîne - traitement du JSON malformé avec ""
                    elif isinstance(data_json_raw, str):
                        cleaned = data_json_raw.strip()

                        # Si on voit des "" partout, c'est du JSON avec échappement
                        if '""' in cleaned:
                            # Remplacer les "" par "
                            cleaned = cleaned.replace('""', '"')
                            print(f"  Après replace: {repr(cleaned[:100])}")

                        # Si ça commence par '"{' c'est encore encodé
                        if cleaned.startswith('"') and cleaned.endswith('"'):
                            try:
                                cleaned = json.loads(cleaned)
                                print(f"  Après json.loads externe: {repr(cleaned[:100])}")
                            except:
                                pass

                        # Parser le JSON final
                        if isinstance(cleaned, str):
                            try:
                                k = json.loads(cleaned)
                            except JSONDecodeError as e:
                                raise ValueError(f"JSON invalide pour record {record_identifier}: {cleaned[:100]}")
                        else:
                            k = cleaned
                    else:
                        raise ValueError(f"Type inattendu: {type(data_json_raw)}")

                    # Vérifier
                    if not isinstance(k, dict):
                        raise ValueError(f"Pas un dict: {type(k)}")

                    print(f"  Clés: {list(k.keys())[:5]}")

                    # ... RESTE DU CODE (GPS, attachments, data, etc.) ...

                    # GPS
                    ma_list = k.get("_geolocation", [])

                    # ATTACHMENTS
                    attachments = k.get("_attachments", [])
                    attachments_map = {
                        att.get("question_xpath"): att
                        for att in attachments
                        if att.get("question_xpath")
                    }
                    # ==========================================
                    # MAPPING CORRIGÉ DES DONNÉES
                    # ==========================================
                    data = {
                        # Dates d'installation
                        'date_installation': extract_datetime(k.get("installation_starlink/info_general/date_installation", "")),
                        'date_heure_arrive': extract_datetime(k.get("installation_starlink/info_general/heure_arrive", "")),
                        'date_heure_debut': extract_datetime(k.get("installation_starlink/info_general/heure_debut_installation", "")),
                        'date_heure_fin': extract_datetime(k.get("installation_starlink/info_general/heure_fin_installation", "")),
                        'date_heure_depart': extract_datetime(k.get("installation_starlink/info_general/heure_depart", "")),

                        # Informations client
                        'nom_client': k.get("installation_starlink/info_general/nom_client", ""),
                        'code_client': k.get("installation_starlink/info_general/code_client", ""),
                        'personne_contact': k.get("installation_starlink/info_general/personne_contact_nom", ""),
                        'telephone': k.get("installation_starlink/info_general/telephone", ""),
                        'adresse_email': k.get("installation_starlink/info_general/adressemail", ""),

                        # Localisation
                        'site': k.get("installation_starlink/info_general/site", ""),
                        'adresse_site': k.get("installation_starlink/info_general/adresse_site", ""),

                        # Coordonnées GPS
                        "latitude": ma_list[0] if len(ma_list) > 0 else -1,
                        "longitude": ma_list[1] if len(ma_list) > 1 else -1,

                        'province_id_id': k.get("installation_starlink/info_general/province_id", ""),
                        'commune_id_id': k.get("installation_starlink/info_general/commune_id", ""),
                        'zone_id_id': k.get("installation_starlink/info_general/zone_id", ""),
                        'colline_id_id': k.get("installation_starlink/info_general/colline_id", ""),

                        # Kit et équipement
                        'type_kit_id_id': k.get("installation_starlink/detail_info/type_kit", ""),
                        'numero_kit': k.get("installation_starlink/detail_info/numero_kit", ""),
                        'installation_kit_id': k.get("installation_starlink/detail_info/service_demande/installation_kit", ""),
                        'type_abonnement_id_id': k.get("installation_starlink/detail_info/service_demande/typeabonnement", ""),
                        'abonnement_id': int(k.get("installation_starlink/detail_info/service_demande/typeabonnement")) if k.get("installation_starlink/detail_info/service_demande/typeabonnement") else None,

                        # Installation
                        'coordonne_releve_id': k.get("installation_starlink/info_complementaire/Cordonnee_releve", ""),
                        'installation_avec_support': int(k.get("installation_starlink/detail_info/installation_avec_support")) if k.get("installation_starlink/detail_info/installation_avec_support") else None,
                        'id_installation_support_type': int(k.get("installation_starlink/detail_info/installation_support_type")) if k.get("installation_starlink/detail_info/installation_support_type") else None,
                        'chemin_cable': None,  # Non présent dans le JSON
                        'autre_chemin_cable': None,  # Non présent dans le JSON
                        # 'emplacement_valide_avec_client': k.get("installation_starlink/detail_info/verification_kit/emplacement_valide_avec_client", ""),
                        'emplacement_valide_avec_client': to_boolean(
                            k.get(
                                "installation_starlink/detail_info/verification_kit/emplacement_valide_avec_client"
                            )
                        ),

                        # Problèmes et solutions
                        'probleme': k.get("installation_starlink/info_complementaire/probleme", ""),
                        'probleme_id': k.get("installation_starlink/info_complementaire/probleme_id", ""),
                        'solution': k.get("installation_starlink/info_complementaire/solution", ""),

                        # Situation
                        'situation': k.get("installation_starlink/info_complementaire/situation_trouve", ""),
                        # precise_situation
                        'autre_situation': k.get("installation_starlink/info_complementaire/precise_situation", ""),
                        'etat_installation_id': k.get("installation_starlink/info_general/etat_installation", ""),
                        # 'autre_raison_installation': None,  # Non présent dans le JSON
                        'autre_raison_installation': k.get("installation_starlink/installation_partcielle/autre_raison", ""),
                        # 'autre_equipement': None,  # Non présent dans le JSON
                        'autre_equipement': k.get("installation_starlink/installation_partcielle/element_reste", ""),
                        'element_restant': None,  # Non présent dans le JSON (erreur de syntaxe dans votre code ::)
                        'remarque_id': k.get("installation_starlink/info_complementaire/remarque_id", ""),
                        'autre_remarque': k.get("installation_starlink/info_complementaire/autre_remarque", ""),

                        # Signatures et représentants
                        'nom_representant': k.get("installation_starlink/info_complementaire/nom_representant", ""),
                        'fonction_representant': k.get("installation_starlink/info_complementaire/fonction_representant", ""),
                        'signature_representant': "",  # Géré via attachments_map plus bas

                        # Fichiers et photos - Gérés via attachments_map
                        'path_photo': "",  # Sera rempli avec image_wifi
                        'path_signature': "",  # Sera rempli avec signature_representant
                        'path_kit_installe': "",  # Géré dans la boucle imagekit
                        'facture_kit': None,  # Non présent dans le JSON

                        # Références et métadonnées
                        'reference_demande': k.get("installation_starlink/info_complementaire/reference_demande", ""),
                        'reference_existe': None,  # Non présent dans le JSON
                        # 'id_json': k.get("_id", ""),
                        'id_json': record.id_json,
                        'device': k.get("deviceid", ""),
                        'is_pv': False,  # Non présent, valeur par défaut

                        # Achat et fournisseur
                        'abonnement_id': int(k.get("installation_starlink/detail_info/service_demande/achat_chezqui_id")) if k.get("installation_starlink/detail_info/service_demande/achat_chezqui_id") else None,
                        # 'achat_chez_qui': None,  # Non présent dans le JSON
                        'autre_achat_chezqui': k.get("installation_starlink/detail_info/service_demande/autre_achant", ""),
                        # 'autre_achat_chezqui': None,  # Non présent dans le JSON

                        # Secteur d'activité
                        'id_secteur_activite_id': k.get("installation_starlink/detail_info/verification_kit/secteur_activite", ""),
                        'autre_secteur_activite': k.get("installation_starlink/detail_info/verification_kit/autre_secteur", ""),

                        # Niveau signal
                        'niveau_signale': k.get("installation_starlink/info_complementaire/niveau_siganl", ""),

                    }
                    # =========================
                    # SIGNATURE CLIENT
                    # =========================

                    image_wifi_xpath = "installation_starlink/info_complementaire/image_wifi"
                    image_wifi_attachment = attachments_map.get(image_wifi_xpath)

                    path_signature_xpath = "installation_starlink/info_complementaire/signature_representant"
                    path_signature_attachment = attachments_map.get(path_signature_xpath)

                    if image_wifi_attachment:
                        data["path_photo"] = download_attachment(image_wifi_attachment)

                    if path_signature_attachment:
                        data["path_signature"] = download_attachment(path_signature_attachment)

                    # Créer l'enregistrement principal
                    installation = starlink_installation.objects.create(**data)

                    # Supprimer anciens liés (sécurité)
                    # starlink_installation_technicien.objects.filter(installation_id=installation).delete()
                    # starlink_installation_image_kit.objects.filter(id_installation=installation).delete()

                    # ==========================================
                    # TECHNICIENS - CORRIGÉ
                    # ==========================================
                      # =========================
                    # TECHNICIENS
                    # =========================

                    techniciens_data = k.get("installation_starlink/techniciens", [])

                    for index, item in enumerate(techniciens_data, start=1):

                        tech_id = item.get(
                            "installation_starlink/techniciens/technicien_affecte"
                        )

                        tech_data = {
                            "installation_id": installation,
                            "id_technicien_id": int(tech_id)
                            if tech_id and str(tech_id).isdigit()
                            else None,
                            "autre_technicien": item.get(
                                "installation_starlink/techniciens/autre_technicien", ""
                            ),
                        }

                        signature_xpath = f"installation_starlink/techniciens[{index}]/signature_technicien"
                        signature_attachment = attachments_map.get(signature_xpath)

                        if signature_attachment:
                            tech_data["path_signature_technicien"] = download_attachment(signature_attachment)

                        starlink_installation_technicien.objects.create(**tech_data)
                    # =========================
                    # UTILISATION PREVUE
                    # =========================

                    raw_value = k.get("installation_starlink/detail_info/verification_kit/validation_kit", "")
                    values = parse_space_separated_values(raw_value)

                    for util_id in values:
                        starlink_installation_validation_kit.objects.create(
                            installation_starlink_id=installation,
                            id_validation_id=util_id
                        )
                    # ==========================================
                    # INSTALLATION PARTIELLE
                    # ==========================================
                    raisons_data = k.get("installation_starlink/installation_partcielle/raison_installation", "")
                    raisons = parse_space_separated_values(raisons_data)

                    for raison_id in raisons:
                        starlink_installation_raison_instalation_partielle.objects.create(
                            starlink_installation_id=installation,
                            id_raison_insta_partielle_id=int(raison_id)
                        )

                    # ==========================================
                    #  EQUIPEMENTS INSTALLES
                    # ==========================================

                    equipmts_data = k.get("installation_starlink/installation_partcielle/equipement_installe", "")
                    equipements = parse_space_separated_values(equipmts_data)

                    for equipement_id in equipements:
                        starlink_installation_equipement_kit.objects.create(
                            installation_starlink_id=installation,
                            id_equipement_id=int(equipement_id)
                        )

                    # ==========================================
                    # IMAGES - CORRIGÉ
                    # ==========================================

                    test=[]
                    for xpath, att in attachments_map.items():

                        if xpath.startswith("installation_starlink/imagekit[") and xpath.endswith("image_kit_installe"):

                            image_file = download_attachment(att)
                            test.append({
                                "xpath": xpath,
                                "filename": att.get("filename"),
                                "download_url": att.get("download_url"),
                                "image_file": image_file.name if image_file else None
                            })

                            if image_file: #create TB
                                starlink_installation_image_kit.objects.create(
                                    id_installation=installation,
                                    path_kit_image=image_file
                                )


                    # =========================
                    # MARQUER COMME TRAITE
                    # =========================

                    record.traite = True
                    record.save(update_fields=["traite"])
                    processed_ids.append(record.id_json)

                    results.append({
                        # "test": test,
                        "id_installation": installation.pk,
                        "json_id": record.id_json,
                        "status": "success"
                    })

            except Exception as e:
                results.append({
                    "json_id": getattr(record, "id_json", "unknown"),
                    "status": "error",
                    "error": str(e),
                    "traceback": traceback.format_exc()
                })
                continue

        return Response({
            "message": "Traitement terminé",
            "total": records_to_process.count(),
            "processed": len(processed_ids),
            "results": results
        }, status=status.HTTP_200_OK)

    except Exception as e:
        return Response({
            "message": "Erreur lors du traitement.",
            "error": str(e),
            "traceback": traceback.format_exc()
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)




# import json
# from json import JSONDecodeError
# @api_view(['GET'])
# @permission_classes([AllowAny])
# def traitement_starlink_installation_auto(request):
#     try:
#         records_to_process = starlink_installation_json.objects.filter(traite=False).order_by('date_insertion')[:10]

#         if not records_to_process.exists():
#             return Response({
#                 "message": "Aucun enregistrement non traité trouvé.",
#                 "count": 0
#             }, status=status.HTTP_200_OK)

#         results = []
#         processed_ids = []

#         for record in records_to_process:
#             record_identifier = getattr(record, 'id_json', getattr(record, 'pk', 'unknown'))

#             try:
#                 with transaction.atomic():
#                     data_json_raw = record.data_json

#                     # DEBUG
#                     print(f"DEBUG Record {record_identifier}: {repr(data_json_raw[:100])}")

#                     # Cas 1: None ou vide
#                     if not data_json_raw:
#                         raise ValueError(f"data_json vide pour record {record_identifier}")

#                     # Cas 2: Déjà un dict
#                     if isinstance(data_json_raw, dict):
#                         k = data_json_raw

#                     # Cas 3: Chaîne - traitement du JSON malformé avec ""
#                     elif isinstance(data_json_raw, str):
#                         cleaned = data_json_raw.strip()

#                         # Si on voit des "" partout, c'est du JSON avec échappement
#                         if '""' in cleaned:
#                             # Remplacer les "" par "
#                             cleaned = cleaned.replace('""', '"')
#                             print(f"  Après replace: {repr(cleaned[:100])}")

#                         # Si ça commence par '"{' c'est encore encodé
#                         if cleaned.startswith('"') and cleaned.endswith('"'):
#                             try:
#                                 cleaned = json.loads(cleaned)
#                                 print(f"  Après json.loads externe: {repr(cleaned[:100])}")
#                             except:
#                                 pass

#                         # Parser le JSON final
#                         if isinstance(cleaned, str):
#                             try:
#                                 k = json.loads(cleaned)
#                             except JSONDecodeError as e:
#                                 raise ValueError(f"JSON invalide pour record {record_identifier}: {cleaned[:100]}")
#                         else:
#                             k = cleaned
#                     else:
#                         raise ValueError(f"Type inattendu: {type(data_json_raw)}")

#                     # Vérifier
#                     if not isinstance(k, dict):
#                         raise ValueError(f"Pas un dict: {type(k)}")

#                     print(f"  Clés: {list(k.keys())[:5]}")

#                     # ... RESTE DU CODE (GPS, attachments, data, etc.) ...

#                     # GPS
#                     ma_list = k.get("_geolocation", [])

#                     # ATTACHMENTS
#                     attachments = k.get("_attachments", [])
#                     attachments_map = {
#                         att.get("question_xpath"): att
#                         for att in attachments
#                         if att.get("question_xpath")
#                     }
#                     # ==========================================
#                     # MAPPING CORRIGÉ DES DONNÉES
#                     # ==========================================
#                     data = {
#                         # Dates d'installation
#                         'date_installation': extract_datetime(k.get("installation_starlink/info_general/date_installation", "")),
#                         'date_heure_arrive': extract_datetime(k.get("installation_starlink/info_general/heure_arrive", "")),
#                         'date_heure_debut': extract_datetime(k.get("installation_starlink/info_general/heure_debut_installation", "")),
#                         'date_heure_fin': extract_datetime(k.get("installation_starlink/info_general/heure_fin_installation", "")),
#                         'date_heure_depart': extract_datetime(k.get("installation_starlink/info_general/heure_depart", "")),

#                         # Informations client
#                         'nom_client': k.get("installation_starlink/info_general/nom_client", ""),
#                         'code_client': k.get("installation_starlink/info_general/code_client", ""),
#                         'personne_contact': k.get("installation_starlink/info_general/personne_contact_nom", ""),
#                         'telephone': k.get("installation_starlink/info_general/telephone", ""),
#                         'adresse_email': k.get("installation_starlink/info_general/adressemail", ""),

#                         # Localisation
#                         'site': k.get("installation_starlink/info_general/site", ""),
#                         'adresse_site': k.get("installation_starlink/info_general/adresse_site", ""),

#                         # Coordonnées GPS
#                         "latitude": ma_list[0] if len(ma_list) > 0 else -1,
#                         "longitude": ma_list[1] if len(ma_list) > 1 else -1,

#                         'province_id_id': k.get("installation_starlink/info_general/province_id", ""),
#                         'commune_id_id': k.get("installation_starlink/info_general/commune_id", ""),
#                         'zone_id_id': k.get("installation_starlink/info_general/zone_id", ""),
#                         'colline_id_id': k.get("installation_starlink/info_general/colline_id", ""),

#                         # Kit et équipement
#                         'type_kit_id_id': k.get("installation_starlink/detail_info/type_kit", ""),
#                         'numero_kit': k.get("installation_starlink/detail_info/numero_kit", ""),
#                         'installation_kit_id': k.get("installation_starlink/detail_info/service_demande/installation_kit", ""),
#                         'type_abonnement_id_id': k.get("installation_starlink/detail_info/service_demande/typeabonnement", ""),
#                         'abonnement_id': int(k.get("installation_starlink/detail_info/service_demande/typeabonnement")) if k.get("installation_starlink/detail_info/service_demande/typeabonnement") else None,

#                         # Installation
#                         'coordonne_releve_id': k.get("installation_starlink/info_complementaire/Cordonnee_releve", ""),
#                         'installation_avec_support': int(k.get("installation_starlink/detail_info/installation_avec_support")) if k.get("installation_starlink/detail_info/installation_avec_support") else None,
#                         'id_installation_support_type': int(k.get("installation_starlink/detail_info/installation_support_type")) if k.get("installation_starlink/detail_info/installation_support_type") else None,
#                         'chemin_cable': None,  # Non présent dans le JSON
#                         'autre_chemin_cable': None,  # Non présent dans le JSON
#                         'emplacement_valide_avec_client': k.get("installation_starlink/detail_info/verification_kit/emplacement_valide_avec_client", ""),

#                         # Problèmes et solutions
#                         'probleme': k.get("installation_starlink/info_complementaire/probleme", ""),
#                         'probleme_id': k.get("installation_starlink/info_complementaire/probleme_id", ""),
#                         'solution': k.get("installation_starlink/info_complementaire/solution", ""),

#                         # Situation
#                         'situation': k.get("installation_starlink/info_complementaire/situation_trouve", ""),
#                         # precise_situation
#                         'autre_situation': k.get("installation_starlink/info_complementaire/precise_situation", ""),
#                         'etat_installation_id': k.get("installation_starlink/info_general/etat_installation", ""),
#                         # 'autre_raison_installation': None,  # Non présent dans le JSON
#                         'autre_raison_installation': k.get("installation_starlink/installation_partcielle/autre_raison", ""),
#                         # 'autre_equipement': None,  # Non présent dans le JSON
#                         'autre_equipement': k.get("installation_starlink/installation_partcielle/element_reste", ""),
#                         'element_restant': None,  # Non présent dans le JSON (erreur de syntaxe dans votre code ::)
#                         'remarque_id': k.get("installation_starlink/info_complementaire/remarque_id", ""),
#                         'autre_remarque': k.get("installation_starlink/info_complementaire/autre_remarque", ""),

#                         # Signatures et représentants
#                         'nom_representant': k.get("installation_starlink/info_complementaire/nom_representant", ""),
#                         'fonction_representant': k.get("installation_starlink/info_complementaire/fonction_representant", ""),
#                         'signature_representant': "",  # Géré via attachments_map plus bas

#                         # Fichiers et photos - Gérés via attachments_map
#                         'path_photo': "",  # Sera rempli avec image_wifi
#                         'path_signature': "",  # Sera rempli avec signature_representant
#                         'path_kit_installe': "",  # Géré dans la boucle imagekit
#                         'facture_kit': None,  # Non présent dans le JSON

#                         # Références et métadonnées
#                         'reference_demande': k.get("installation_starlink/info_complementaire/reference_demande", ""),
#                         'reference_existe': None,  # Non présent dans le JSON
#                         # 'id_json': k.get("_id", ""),
#                         'id_json': record.id_json,
#                         'device': k.get("deviceid", ""),
#                         'is_pv': False,  # Non présent, valeur par défaut

#                         # Achat et fournisseur
#                         'abonnement_id': int(k.get("installation_starlink/detail_info/service_demande/achat_chezqui_id")) if k.get("installation_starlink/detail_info/service_demande/achat_chezqui_id") else None,
#                         # 'achat_chez_qui': None,  # Non présent dans le JSON
#                         'autre_achat_chezqui': k.get("installation_starlink/detail_info/service_demande/autre_achant", ""),
#                         # 'autre_achat_chezqui': None,  # Non présent dans le JSON

#                         # Secteur d'activité
#                         'id_secteur_activite_id': k.get("installation_starlink/detail_info/verification_kit/secteur_activite", ""),
#                         'autre_secteur_activite': k.get("installation_starlink/detail_info/verification_kit/autre_secteur", ""),

#                         # Niveau signal
#                         'niveau_signale': k.get("installation_starlink/info_complementaire/niveau_siganl", ""),

#                     }
#                     # =========================
#                     # SIGNATURE CLIENT
#                     # =========================

#                     image_wifi_xpath = "installation_starlink/info_complementaire/image_wifi"
#                     image_wifi_attachment = attachments_map.get(image_wifi_xpath)

#                     path_signature_xpath = "installation_starlink/info_complementaire/signature_representant"
#                     path_signature_attachment = attachments_map.get(path_signature_xpath)

#                     if image_wifi_attachment:
#                         data["path_photo"] = download_attachment(image_wifi_attachment)

#                     if path_signature_attachment:
#                         data["path_signature"] = download_attachment(path_signature_attachment)

#                     # Créer l'enregistrement principal
#                     installation = starlink_installation.objects.create(**data)

#                     # Supprimer anciens liés (sécurité)
#                     # starlink_installation_technicien.objects.filter(installation_id=installation).delete()
#                     # starlink_installation_image_kit.objects.filter(id_installation=installation).delete()

#                     # ==========================================
#                     # TECHNICIENS - CORRIGÉ
#                     # ==========================================
#                       # =========================
#                     # TECHNICIENS
#                     # =========================

#                     techniciens_data = k.get("installation_starlink/techniciens", [])

#                     for index, item in enumerate(techniciens_data, start=1):

#                         tech_id = item.get(
#                             "installation_starlink/techniciens/technicien_affecte"
#                         )

#                         tech_data = {
#                             "installation_id": installation,
#                             "id_technicien_id": int(tech_id)
#                             if tech_id and str(tech_id).isdigit()
#                             else None,
#                             "autre_technicien": item.get(
#                                 "installation_starlink/techniciens/autre_technicien", ""
#                             ),
#                         }

#                         signature_xpath = f"installation_starlink/techniciens[{index}]/signature_technicien"
#                         signature_attachment = attachments_map.get(signature_xpath)

#                         if signature_attachment:
#                             tech_data["path_signature_technicien"] = download_attachment(signature_attachment)

#                         starlink_installation_technicien.objects.create(**tech_data)
#                     # =========================
#                     # UTILISATION PREVUE
#                     # =========================

#                     raw_value = k.get("installation_starlink/detail_info/verification_kit/validation_kit", "")
#                     values = parse_space_separated_values(raw_value)

#                     for util_id in values:
#                         starlink_installation_validation_kit.objects.create(
#                             installation_starlink_id=installation,
#                             id_validation_id=util_id
#                         )
#                     # ==========================================
#                     # INSTALLATION PARTIELLE
#                     # ==========================================
#                     raisons_data = k.get("installation_starlink/installation_partcielle/raison_installation", "")
#                     raisons = parse_space_separated_values(raisons_data)

#                     for raison_id in raisons:
#                         starlink_installation_raison_instalation_partielle.objects.create(
#                             starlink_installation_id=installation,
#                             id_raison_insta_partielle_id=int(raison_id)
#                         )

#                     # ==========================================
#                     #  EQUIPEMENTS INSTALLES
#                     # ==========================================

#                     equipmts_data = k.get("installation_starlink/installation_partcielle/equipement_installe", "")
#                     equipements = parse_space_separated_values(equipmts_data)

#                     for equipement_id in equipements:
#                         starlink_installation_equipement_kit.objects.create(
#                             installation_starlink_id=installation,
#                             id_equipement_id=int(equipement_id)
#                         )

#                     # ==========================================
#                     # IMAGES - CORRIGÉ
#                     # ==========================================

#                     test=[]
#                     for xpath, att in attachments_map.items():

#                         if xpath.startswith("installation_starlink/imagekit[") and xpath.endswith("image_kit_installe"):

#                             image_file = download_attachment(att)
#                             test.append({
#                                 "xpath": xpath,
#                                 "filename": att.get("filename"),
#                                 "download_url": att.get("download_url"),
#                                 "image_file": image_file.name if image_file else None
#                             })

#                             if image_file: #create TB
#                                 starlink_installation_image_kit.objects.create(
#                                     id_installation=installation,
#                                     path_kit_image=image_file
#                                 )


#                     # =========================
#                     # MARQUER COMME TRAITE
#                     # =========================

#                     record.traite = True
#                     record.save(update_fields=["traite"])
#                     processed_ids.append(record.id_json)

#                     results.append({
#                         # "test": test,
#                         "id_installation": installation.pk,
#                         "json_id": record.id_json,
#                         "status": "success"
#                     })

#             except Exception as e:
#                 results.append({
#                     "json_id": getattr(record, "id_json", "unknown"),
#                     "status": "error",
#                     "error": str(e),
#                     "traceback": traceback.format_exc()
#                 })
#                 continue

#         return Response({
#             "message": "Traitement terminé",
#             "total": records_to_process.count(),
#             "processed": len(processed_ids),
#             "results": results
#         }, status=status.HTTP_200_OK)

#     except Exception as e:
#         return Response({
#             "message": "Erreur lors du traitement.",
#             "error": str(e),
#             "traceback": traceback.format_exc()
#         }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
