# views.py
from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import InsattationKitStarlinkJson
from .serializers import InsattationKitStarlinkJsonSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter


from rest_framework.decorators import api_view ,permission_classes
from rest_framework import permissions
import json
from rest_framework.response import Response
from rest_framework import status



from datetime import datetime
from django.db import transaction
from rest_framework.permissions import AllowAny


class InsattationKitStarlinkJsonAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = InsattationKitStarlinkJson.objects.all().order_by('-date_insertion')
    serializer_class = InsattationKitStarlinkJsonSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    pagination_class=CustomPagination 
    search_fields = [
        'data_json'
    ]
    filterset_fields = [
        'id_json',
        'traite',
        'date_insertion',
    ]

@api_view(['POST'])
# @permission_classes([permissions.AllowAny])
def installation_kit_starlink_json_insert(request):
    objet_envoye_json = json.dumps(request.data)  # Convertir l'objet JSON en une chaîne JSON valide

    # Assigner un nom à l'objet envoyé sous la clé "JSON" 
    data = {"data_json": objet_envoye_json}
    starlink_survey_json = InsattationKitStarlinkJsonSerializer(data=data)
    if starlink_survey_json.is_valid(raise_exception=True):
        starlink_survey_json.save() 
       
        return Response({"message": "Données enregistrées avec succès"}, status=status.HTTP_200_OK)


#=================================================================
import json
import uuid
import traceback
from json import JSONDecodeError

from django.db import transaction
from django.utils import timezone
from django.utils.dateparse import parse_datetime, parse_date

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status

# ==========================================
# IMPORTS DES MODELES (à ajuster selon les chemins réels de tes apps)
# ==========================================
# Table brute PARTAGEE entre le kit Starlink et la fiche d'acceptation.
# CORRECTIF : cet import avait disparu du fichier -> NameError garanti,
# puisque InsattationKitStarlinkJson est utilisé plus bas.


from nyakiriza_app.modules.fiche_acceptation.models import FicheAcceptation
from nyakiriza_app.modules.installation.models import Installation
from nyakiriza_app.modules.site_reference.models import SiteReference
from nyakiriza_app.modules.controle_catalogue.models import ControleCatalogue
from nyakiriza_app.modules.controle_reponse.models import ControleReponse
from nyakiriza_app.modules.photo_catalogue.models import PhotoCatalogue
from nyakiriza_app.modules.photo_acceptation.models import PhotoAcceptation
from nyakiriza_app.modules.signature_catalogue.models import SignatureCatalogue
from nyakiriza_app.modules.signature_acceptation.models import SignatureAcceptation
from nyakiriza_app.modules.installateur.models import Installateur
from nyakiriza_app.modules.fiche_installateur.models import FicheInstallateur
from nyakiriza_app.modules.mesure_fonctionnement.models import MesureFonctionnement
from nyakiriza_app.modules.journal_audit.models import JournalAudit

import requests
from django.core.files.base import ContentFile

# CORRECTIF : le jeton d'API doit être défini avec "=" (affectation), pas ":"
# (annotation de type). Avec ":", KOBOTOOLBOX_API_TOKEN n'était jamais
# réellement assigné -> NameError au premier appel de download_attachment.
# À déplacer idéalement dans settings.py plutôt qu'en dur ici.
KOBOTOOLBOX_API_TOKEN = 'c47683cf8a349b297282c91e558b41119547368c'


def download_attachment(attachment):
    """
    Télécharge une pièce jointe KoBo depuis son download_url et la
    retourne sous forme de fichier Django (ContentFile) prêt à être
    assigné à un champ FileField/ImageField.

    KoBo fournit directement l'URL de téléchargement dans l'objet
    attachment (_attachments) ; il suffit de faire la requête HTTP
    et de stocker le contenu binaire obtenu.
    """
    download_url = attachment.get("download_url")
    if not download_url:
        return None

    try:
        headers = {
            "Authorization": f"Token {KOBOTOOLBOX_API_TOKEN}",
        }
        response = requests.get(
            download_url,
            headers=headers,
            timeout=30,
        )
        response.raise_for_status()
    except requests.RequestException:
        return None

    filename = attachment.get("media_file_basename") or attachment.get("filename", "fichier")
    return ContentFile(response.content, name=filename)


# ==========================================
# DISCRIMINANT DE FORMULAIRE
# La table installation_kit_starlink_json est partagée entre plusieurs
# formulaires ODK. On identifie ici les soumissions "fiche d'acceptation".
# ==========================================

# Identifiant KoBo du formulaire fiche d'acceptation (_xform_id_string).
# A METTRE A JOUR si le formulaire est redéployé sous un nouvel id.
FICHE_ACCEPTATION_XFORM_ID = "aw4EnDhsdQoN9Jekj9Q7WV"

# Clés propres au formulaire fiche d'acceptation, utilisées en filet de
# sécurité si le formulaire change d'xform_id (nouvelle version déployée).
FICHE_ACCEPTATION_MARKER_KEYS = (
    "identification/nom_reference",
    "conclusion/decision_acceptation",
)

# Nombre d'enregistrements bruts (toutes formulaires confondus) examinés
# à chaque exécution avant de s'arrêter, pour éviter de scanner toute la
# table si beaucoup de soumissions "kit" non traitées s'accumulent.
BATCH_SCAN_SIZE = 100

# Nombre de fiches d'acceptation effectivement traitées par exécution.
BATCH_PROCESS_SIZE = 10


def parse_data_json_field(data_json_raw, record_identifier):
    """
    Parse défensif du champ data_json (TextField), qui peut arriver
    sous forme de dict déjà décodé, de JSON valide, ou (cas plus rare)
    de JSON ré-encodé avec des guillemets doublés.

    Le JSON classique est toujours essayé en premier : le repli sur les
    guillemets doublés ne doit s'appliquer qu'en dernier recours, car un
    JSON valide peut légitimement contenir des valeurs vides ("") qui ne
    doivent surtout pas être altérées par ce remplacement.
    """
    if not data_json_raw:
        raise ValueError(f"data_json vide pour record {record_identifier}")

    if isinstance(data_json_raw, dict):
        return data_json_raw

    if not isinstance(data_json_raw, str):
        raise ValueError(f"Type inattendu: {type(data_json_raw)}")

    cleaned = data_json_raw.strip()

    # Tentative 1 : JSON valide tel quel (cas normal, le plus fréquent).
    try:
        k = json.loads(cleaned)
        if isinstance(k, dict):
            return k
        raise ValueError(f"Pas un dict: {type(k)}")
    except JSONDecodeError:
        pass

    # Tentative 2 (repli) : JSON ré-encodé avec guillemets doublés.
    repaired = cleaned.replace('""', '"')

    if repaired.startswith('"') and repaired.endswith('"'):
        try:
            repaired = json.loads(repaired)
        except JSONDecodeError:
            pass

    if isinstance(repaired, str):
        try:
            k = json.loads(repaired)
        except JSONDecodeError:
            raise ValueError(
                f"JSON invalide pour record {record_identifier}: {cleaned[:100]}"
            )
    else:
        k = repaired

    if not isinstance(k, dict):
        raise ValueError(f"Pas un dict: {type(k)}")

    return k


def est_fiche_acceptation(k):
    """Détermine si un enregistrement brut correspond au formulaire
    fiche d'acceptation (par opposition au formulaire kit Starlink,
    ou tout autre formulaire partageant la même table brute)."""
    if k.get("_xform_id_string") == FICHE_ACCEPTATION_XFORM_ID:
        return True
    return all(key in k for key in FICHE_ACCEPTATION_MARKER_KEYS)


# ==========================================
# XPATHS DES 32 CONTROLES (ordre = ordre_affichage du catalogue)
# code_odk = dernier segment du xpath => dérivé automatiquement
# ==========================================
CONTROLE_XPATHS = [
    "antenne/ant_batiment_pv",
    "antenne/ant_zone_degagee",
    "antenne/ant_fixation",
    "antenne/ant_ombre_pv",
    "antenne/ant_boulons",
    "antenne/ant_orientation",
    "antenne/ant_terre",
    "cables/cab_origine",
    "cables/cab_colliers_uv",
    "cables/cab_protection",
    "cables/cab_proprete",
    "cables/cab_goutte_eau",
    "cables/cab_etancheite",
    "routeur_starlink/rsl_local",
    "routeur_starlink/rsl_abri",
    "routeur_starlink/rsl_connexion",
    "routeur_starlink/rsl_alimentation",
    "routeur_qos/qos_emplacement",
    "routeur_qos/qos_modele",
    "routeur_qos/qos_abri",
    "routeur_qos/qos_raccordement",
    "routeur_qos/qos_protection_cable",
    "routeur_qos/qos_proprete_cable",
    "routeur_qos/qos_goutte_eau",
    "routeur_qos/qos_etancheite",
    "community/community_securite",
    "community/community_alimentation",
    "fonctionnement/suivi_photos",
    "fonctionnement/suivi_plateforme",
    "fonctionnement/suivi_pv",
    "fonctionnement/suivi_distance",
    "fonctionnement/suivi_formation",
]


def to_decimal_or_none(value):
    """Convertit une chaine en float/Decimal-compatible, sinon None."""
    if value in (None, ""):
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def to_int_or_none(value):
    if value in (None, ""):
        return None
    try:
        return int(float(value))
    except (TypeError, ValueError):
        return None


def parse_date_or_none(raw_value):
    """Comme parse_date, mais tolère None/valeur vide sans lever d'exception.
    CORRECTIF : parse_date(None) lève TypeError ("fromisoformat: argument
    must be str"), ce qui arrive dès qu'un champ conditionnel du formulaire
    (ex: date_limite_correction) est absent du JSON."""
    if not raw_value:
        return None
    return parse_date(raw_value)


def parse_geopoint(raw_value):
    """
    Parse un geopoint KoBo au format "lat lon altitude precision".
    Retourne (latitude, longitude, altitude, precision) en float ou None.
    """
    if not raw_value:
        return None, None, None, None

    parts = str(raw_value).strip().split(" ")
    lat = to_decimal_or_none(parts[0]) if len(parts) > 0 else None
    lon = to_decimal_or_none(parts[1]) if len(parts) > 1 else None
    alt = to_decimal_or_none(parts[2]) if len(parts) > 2 else None
    prec = to_decimal_or_none(parts[3]) if len(parts) > 3 else None
    return lat, lon, alt, prec


def parse_kobo_datetime(raw_value):
    """Parse une date/heure ISO KoBo (ex: '2026-09-17T09:31:08.544+02:00')."""
    if not raw_value:
        return None
    dt = parse_datetime(raw_value)
    return dt


@api_view(['GET'])
# @permission_classes([AllowAny])
# ATTENTION : cette ligne est commentée -> l'endpoint utilise la permission
# par défaut de DRF. Si le cron appelle cette route sans authentification,
# elle recevra un 401/403. Décommente si l'appel doit rester public comme
# pour le traitement Starlink.
def traitement_fiche_acceptation_auto(request):
    try:
        # On scanne un lot plus large que le nombre à traiter, car la table
        # est partagée avec d'autres formulaires (ex: kit Starlink) : une
        # partie du lot scanné ne concernera pas la fiche d'acceptation.
        candidate_records = InsattationKitStarlinkJson.objects.filter(
            traite=0
        ).order_by('date_insertion')[:BATCH_SCAN_SIZE]

        if not candidate_records.exists():
            return Response({
                "message": "Aucun enregistrement non traité trouvé.",
                "count": 0
            }, status=status.HTTP_200_OK)

        # ==========================================
        # PRE-CHARGEMENT DES CATALOGUES (une seule requête chacun)
        # ==========================================
        controle_catalogue_map = {
            c.code_odk: c for c in ControleCatalogue.objects.filter(actif=True)
        }
        photo_catalogue_map = {
            p.code_odk: p for p in PhotoCatalogue.objects.filter(actif=True)
        }
        signature_catalogue_map = {
            s.code_odk: s for s in SignatureCatalogue.objects.filter(actif=True)
        }

        results = []
        processed_ids = []
        records_examined = 0
        records_matched = 0

        for record in candidate_records:
            record_identifier = record.id_json
            records_examined += 1

            if records_matched >= BATCH_PROCESS_SIZE:
                break

            # ------------------------------------------------------------
            # 1) Parsing défensif (hors transaction : une erreur de parsing
            #    ne doit pas marquer la ligne comme un échec de traitement,
            #    elle peut simplement appartenir à un autre formulaire).
            # ------------------------------------------------------------
            try:
                k = parse_data_json_field(record.data_json, record_identifier)
            except ValueError as parse_error:
                results.append({
                    "id_json": record_identifier,
                    "status": "error_parsing",
                    "error": str(parse_error),
                })
                continue

            # ------------------------------------------------------------
            # 2) Filtrage : ce n'est pas une fiche d'acceptation -> on ne
            #    touche pas au flag `traite`, l'autre traitement s'en chargera.
            #
            # ATTENTION : ce filtre est commenté dans ta version. Tant qu'il
            # l'est, TOUTE soumission (y compris le formulaire kit Starlink)
            # sera traitée ici comme une fiche d'acceptation et marquée
            # traite=1, ce qui la rendra invisible pour l'autre traitement.
            # Décommente dès que les deux formulaires alimentent la même
            # table en production.
            # ------------------------------------------------------------
            # if not est_fiche_acceptation(k):
            #     continue

            records_matched += 1

            try:
                with transaction.atomic():
                    # ==========================================
                    # ATTACHMENTS (photos + signatures)
                    # ==========================================
                    attachments = k.get("_attachments", [])
                    attachments_map = {
                        att.get("question_xpath"): att
                        for att in attachments
                        if att.get("question_xpath")
                    }

                    # ==========================================
                    # GEOLOCALISATION
                    # ==========================================
                    latitude, longitude, altitude, precision_gps = parse_geopoint(
                        k.get("identification/coordonnees_gps")
                    )

                    # ==========================================
                    # SITE DE REFERENCE
                    # ==========================================
                    code_site_reference = k.get("identification/nom_reference")
                    try:
                        site_reference = SiteReference.objects.get(
                            code_odk=code_site_reference
                        )
                    except SiteReference.DoesNotExist:
                        raise ValueError(
                            f"SiteReference introuvable pour code_odk={code_site_reference}"
                        )

                    # ==========================================
                    # INSTALLATION
                    # Toujours créée : une nouvelle Installation est
                    # générée à chaque soumission de la fiche
                    # d'acceptation (c'est la table principale).
                    # ==========================================
                    numero_kit = k.get("equipements/numero_kit")
                    if not numero_kit:
                        raise ValueError("numero_kit manquant dans le JSON")

                    installation = Installation.objects.create(
                        site_reference_id=site_reference,
                        date_installation=parse_date_or_none(
                            k.get("equipements/date_installation")
                        ),
                        numero_kit=numero_kit,
                        numero_serie_antenne=k.get(
                            "equipements/numero_serie_antenne", ""
                        ),
                        numero_serie_routeur=k.get(
                            "equipements/numero_serie_routeur", ""
                        ),
                        numero_serie_qos=k.get(
                            "equipements/numero_serie_qos", ""
                        ),
                        ssid_wifi=k.get("equipements/ssid_wifi", ""),
                        emplacement_community=k.get(
                            "community/emplacement_community", ""
                        ),
                        longueur_ethernet_m=to_decimal_or_none(
                            k.get("routeur_qos/longueur_ethernet")
                        ),
                    )

                    # ==========================================
                    # FICHE ACCEPTATION
                    # ==========================================
                    id_collecte_raw = k.get("id_collecte")
                    try:
                        id_collecte_odk = uuid.UUID(id_collecte_raw)
                    except (TypeError, ValueError):
                        raise ValueError(
                            f"id_collecte invalide ou manquant: {id_collecte_raw}"
                        )

                    fiche_data = {
                        "installation_id": installation,
                        "id_collecte_odk": id_collecte_odk,
                        "date_collecte": parse_date_or_none(k.get("date_collecte")),
                        "debut_collecte": parse_kobo_datetime(k.get("start")),
                        "fin_collecte": parse_kobo_datetime(k.get("end")),
                        "appareil": k.get("appareil", ""),
                        "latitude_collectee": latitude,
                        "longitude_collectee": longitude,
                        "altitude_m": altitude,
                        "precision_gps_m": precision_gps,
                        "statut": "soumise",
                        "decision_acceptation": k.get(
                            "conclusion/decision_acceptation"
                        ),
                        "modifications_apporter": k.get(
                            "conclusion/modifications_apporter"
                        ),
                        "reserves": k.get("conclusion/reserves"),
                        # CORRECTIF : parse_date_or_none au lieu de parse_date.
                        # Ce champ n'est présent dans le JSON que si la décision
                        # est "avec_reserves" ou "refusee" (cf. le "relevant"
                        # du formulaire) ; sinon k.get(...) renvoie None, et
                        # parse_date(None) plantait avec TypeError.
                        "date_limite_correction": parse_date_or_none(
                            k.get("conclusion/date_limite_correction")
                        ),
                        "nom_representant_site": k.get(
                            "conclusion/nom_representant_site", ""
                        ),
                        "fonction_representant_site": k.get(
                            "conclusion/fonction_representant_site", ""
                        ),
                        "nom_controleur": k.get("conclusion/nom_controleur", ""),
                        "soumis_at": parse_kobo_datetime(
                            k.get("_submission_time")
                        ) or timezone.now(),
                    }

                    fiche = FicheAcceptation.objects.create(**fiche_data)

                    # ==========================================
                    # CONTROLES (32 questions Conforme / Non conforme / N.A.)
                    # ==========================================
                    for xpath in CONTROLE_XPATHS:
                        resultat = k.get(xpath)
                        if resultat is None:
                            continue  # question non répondue (ne devrait pas arriver)

                        code_odk = xpath.rsplit("/", 1)[-1]
                        controle = controle_catalogue_map.get(code_odk)
                        if controle is None:
                            # code_odk inconnu du catalogue -> on log et on continue
                            continue

                        observation = k.get(f"{xpath}_obs", "")

                        ControleReponse.objects.create(
                            fiche_id=fiche,
                            controle_id=controle,
                            resultat=resultat,
                            observation=observation,
                        )

                    # ==========================================
                    # PHOTOS (via _attachments)
                    # ==========================================
                    for xpath, att in attachments_map.items():
                        if not xpath.startswith("preuves_photos/"):
                            continue

                        code_odk = xpath.rsplit("/", 1)[-1]
                        photo_type = photo_catalogue_map.get(code_odk)
                        if photo_type is None:
                            continue

                        image_file = download_attachment(att)
                        if not image_file:
                            continue

                        PhotoAcceptation.objects.create(
                            fiche_id=fiche,
                            photo_type_id=photo_type,
                            uri_fichier=image_file,
                            nom_fichier=att.get("media_file_basename", ""),
                            mime_type=att.get("mimetype", "image/jpeg"),
                        )

                    # ==========================================
                    # SIGNATURES (via _attachments)
                    # ==========================================
                    for xpath, att in attachments_map.items():
                        if not xpath.startswith("conclusion/signature_"):
                            continue

                        code_odk = xpath.rsplit("/", 1)[-1]
                        signature_type = signature_catalogue_map.get(code_odk)
                        if signature_type is None:
                            continue

                        image_file = download_attachment(att)
                        if not image_file:
                            continue

                        # Détermine le nom du signataire selon le type de signature
                        signe_par = {
                            "signature_representant_site": k.get(
                                "conclusion/nom_representant_site", ""
                            ),
                            "signature_installateur": k.get(
                                "conclusion/installateur", ""
                            ),
                            "signature_controleur": k.get(
                                "conclusion/nom_controleur", ""
                            ),
                        }.get(code_odk, "")

                        SignatureAcceptation.objects.create(
                            fiche_id=fiche,
                            signature_type_id=signature_type,
                            uri_fichier=image_file,
                            signe_par=signe_par,
                            signe_at=fiche.soumis_at,
                        )

                    # ==========================================
                    # MESURE DE FONCTIONNEMENT (OneToOne)
                    # ==========================================
                    MesureFonctionnement.objects.create(
                        fiche_id=fiche,
                        debit_descendant_mbps=to_decimal_or_none(
                            k.get("fonctionnement/debit_descendant")
                        ) or 0,
                        debit_montant_mbps=to_decimal_or_none(
                            k.get("fonctionnement/debit_montant")
                        ) or 0,
                        latence_ms=to_int_or_none(
                            k.get("fonctionnement/latence")
                        ) or 0,
                        consommation_actuelle=to_int_or_none(
                            k.get("fonctionnement/consommation_actuelle")
                        ) or 0,
                        quota_abonnement=to_int_or_none(
                            k.get("fonctionnement/quota_abonnement")
                        ) or 0,
                        nombre_personnes_formees=to_int_or_none(
                            k.get("fonctionnement/nb_personnes_formees")
                        ) or 0,
                    )

                    # ==========================================
                    # INSTALLATEUR
                    # Le formulaire est un select fermé (code_odk toujours
                    # valide, y compris le code "autre"). Le nom libre est
                    # dans conclusion/autre_installateur quand code == "autre".
                    # ==========================================
                    code_installateur = k.get("conclusion/installateur")
                    code_installateur = ... # Votre variable existante

                    # try:
                    #     installateur = Installateur.objects.get(code_odk=code_installateur)
                    # except Installateur.DoesNotExist:
                    #     return Response({
                    #         "status": "error",
                    #         "error": f"L'installateur avec le code ODK '{code_installateur}' n'existe pas en base de données."
                    #     }, status=400)
 
                    FicheInstallateur.objects.create(
                        fiche_id=fiche,
                        installateur_id=installateur,
                        # CORRECTIF : None (pas "") quand non "autre",
                        # sinon ck_installateur_autre échoue car
                        # btrim('') = '' viole "btrim(nom_autre) <> ''".
                        nom_autre=k.get("conclusion/autre_installateur") or None
                        if code_installateur == "autre"
                        else None,
                        est_principal=True,
                    )

                    # ==========================================
                    # JOURNAL D'AUDIT
                    # ==========================================
                    JournalAudit.objects.create(
                        fiche_id=fiche,
                        entite="fiche_acceptation",
                        entite_id=str(fiche.fiche_id),
                        # CORRECTIF : "creation" n'est pas dans la liste
                        # autorisée par ck_audit_action. Valeurs valides :
                        # 'INSERT', 'UPDATE', 'DELETE', 'VALIDATION',
                        # 'REJET', 'SYNCHRONISATION'.
                        action="INSERT",
                        nouvelle_valeur={"source": "odk_auto"},
                        auteur="traitement_auto",
                        appareil=k.get("appareil", ""),
                    )

                    # ==========================================
                    # MARQUER COMME TRAITE
                    # Pas de colonne d'erreur sur cette table (contrairement
                    # à SynchronisationOdk) : en cas de succès uniquement,
                    # on passe traite=1. En cas d'échec (bloc except
                    # ci-dessous), traite reste à 0 pour permettre un
                    # nouveau passage au prochain déclenchement.
                    # ==========================================
                    record.traite = 1
                    record.save(update_fields=["traite"])
                    processed_ids.append(record.id_json)

                    results.append({
                        "id_json": record.id_json,
                        "fiche_id": str(fiche.fiche_id),
                        "installation_id": str(installation.pk),
                        "status": "success",
                    })

            except Exception as e:
                # traite reste à 0 : l'enregistrement sera retenté au
                # prochain passage. L'erreur n'est visible que dans la
                # réponse de cet appel (pas de colonne d'erreur en base).
                results.append({
                    "id_json": record_identifier,
                    "status": "error",
                    "error": str(e),
                    "traceback": traceback.format_exc(),
                })
                continue

        return Response({
            "message": "Traitement terminé",
            "records_examines": records_examined,
            "fiches_acceptation_matchees": records_matched,
            "processed": len(processed_ids),
            "results": results,
        }, status=status.HTTP_200_OK)

    except Exception as e:
        return Response({
            "message": "Erreur lors du traitement.",
            "error": str(e),
            "traceback": traceback.format_exc(),
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)