import logging
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Count, Sum, Avg, Q
from django.db.models.functions import TruncDate
from datetime import datetime, timedelta
from starlink_app.modules.starlink_client_kit_abonnement.models import (
    StarlinkClientKitAbonnement
)
from starlink_app.modules.starlink_survey.models import starlink_survey
from starlink_app.modules.starlink_abonnement_paiement.models import (
    starlink_abonnement_paiement
)
from starlink_app.modules.starlink_support_client_request.models import (
    starlink_support_client_request
)
from starlink_app.modules.starlink_proforma_client.models import (
    starlink_proforma_client
)
from drf_spectacular.utils import extend_schema, OpenApiParameter
from drf_spectacular.types import OpenApiTypes
from starlink_app.services.starlink_analytics_service import (
    StarlinkAnalyticsService
)
from .serializers import StarlinkAnalyticsSerializer

logger = logging.getLogger(__name__)


def get_week_start():
    """Retourne le lundi de la semaine en cours"""
    today = datetime.now().date()
    # weekday() retourne 0 pour lundi, 6 pour dimanche
    days_since_monday = today.weekday()
    monday = today - timedelta(days=days_since_monday)
    return monday


class DashboardStatsWeekAPIView(APIView):


    @extend_schema(
        summary="Statistiques de la semaine en cours",
        description="""
        """,
        responses={200: dict}
    )
    def get(self, request):
        # Calculer le lundi de la semaine en cours
        monday = get_week_start()
        today = datetime.now().date()

        # Filtres pour la semaine en cours
        filters_kit = Q(date_insertion__date__gte=monday, date_insertion__date__lte=today)
        filters_survey = Q(date_insertion__date__gte=monday, date_insertion__date__lte=today)
        filters_paiement = Q(date_insertion__date__gte=monday, date_insertion__date__lte=today)
        filters_support = Q(date_insertion__date__gte=monday, date_insertion__date__lte=today)
        filters_proforma = Q(date_insertion__date__gte=monday, date_insertion__date__lte=today)

        # Compteurs totaux de la semaine
        total_kits = StarlinkClientKitAbonnement.objects.filter(filters_kit, statut=1).count()
        total_surveys = starlink_survey.objects.filter(filters_survey).count()
        total_installations = starlink_survey.objects.filter(filters_survey, is_pv_provisoire=1).count()

        montant_stats = starlink_abonnement_paiement.objects.filter(filters_paiement).aggregate(
            total=Sum('montant'),
            moyenne=Avg('montant')
        )

        total_proformas = starlink_proforma_client.objects.filter(filters_proforma).count()
        total_abonnements = StarlinkClientKitAbonnement.objects.filter(filters_kit, statut=1).count()
        total_tickets = starlink_support_client_request.objects.filter(filters_support).count()

        # Récupérer les données par jour
        kits_par_jour = {item['jour']: item['nombre'] for item in StarlinkClientKitAbonnement.objects.filter(
            filters_kit, statut=1
        ).annotate(
            jour=TruncDate('date_insertion')
        ).values('jour').annotate(
            nombre=Count('id')
        )}

        surveys_par_jour = {item['jour']: item['nombre'] for item in starlink_survey.objects.filter(
            filters_survey
        ).annotate(
            jour=TruncDate('date_insertion')
        ).values('jour').annotate(
            nombre=Count('survey_id')
        )}

        installations_par_jour = {item['jour']: item['nombre'] for item in starlink_survey.objects.filter(
            filters_survey, is_pv_provisoire=1
        ).annotate(
            jour=TruncDate('date_insertion')
        ).values('jour').annotate(
            nombre=Count('survey_id')
        )}

        paiements_par_jour = {item['jour']: {'nombre': item['nombre'], 'montant': item['montant_total']}
                              for item in starlink_abonnement_paiement.objects.filter(
            filters_paiement
        ).annotate(
            jour=TruncDate('date_insertion')
        ).values('jour').annotate(
            nombre=Count('id'),
            montant_total=Sum('montant')
        )}

        proformas_par_jour = {item['jour']: item['nombre'] for item in starlink_proforma_client.objects.filter(
            filters_proforma
        ).annotate(
            jour=TruncDate('date_insertion')
        ).values('jour').annotate(
            nombre=Count('id_proforma_client')
        )}

        tickets_par_jour = {item['jour']: item['nombre'] for item in starlink_support_client_request.objects.filter(
            filters_support
        ).annotate(
            jour=TruncDate('date_insertion')
        ).values('jour').annotate(
            nombre=Count('id')
        )}

        # Construire les données par jour de la semaine
        jours_semaine = ['Lundi', 'Mardi', 'Mercredi', 'Jeudi', 'Vendredi', 'Samedi', 'Dimanche']
        donnees_par_jour = {}

        current_date = monday
        while current_date <= today:
            jour_nom = jours_semaine[current_date.weekday()]

            donnees_par_jour[jour_nom] = {
                "date": current_date.strftime('%Y-%m-%d'),
                "kits_vendus": kits_par_jour.get(current_date, 0),
                "surveys_realises": surveys_par_jour.get(current_date, 0),
                "installations": installations_par_jour.get(current_date, 0),
                "paiements": paiements_par_jour.get(current_date, {'nombre': 0, 'montant': 0})['nombre'],
                "montant_recouvre": paiements_par_jour.get(current_date, {'nombre': 0, 'montant': 0})['montant'] or 0,
                "proformas_traites": proformas_par_jour.get(current_date, 0),
                "abonnements_actives": kits_par_jour.get(current_date, 0),  # Même que kits
                "tickets_support": tickets_par_jour.get(current_date, 0)
            }

            current_date += timedelta(days=1)

        # Calculer le nombre de jours écoulés dans la semaine
        nb_jours = (today - monday).days + 1

        data = donnees_par_jour

        return Response(data, status=status.HTTP_200_OK)


class DashboardStatsAggregateAPIView(APIView):

    @extend_schema(
        summary="Statistiques agrégées du dashboard Starlink",
        description="""
        Retourne les statistiques totales, moyennes et journalières.

        IMPORTANT: Les filtres de date s'appliquent à TOUTES les données:
        - Kits vendus: FILTRE PAR DATE (date_insertion)
        - Surveys réalisés: FILTRE PAR DATE (date_survey)
        - Installations: FILTRE PAR DATE (date_insertion)
        - Montant recouvré: FILTRE PAR DATE (date_insertion des paiements)
        - Proformas traités: FILTRE PAR DATE (date_insertion)
        - Abonnements activés: FILTRE PAR DATE (date_insertion)
        - Tickets support: FILTRE PAR DATE (date_insertion)
        """,
        parameters=[
            OpenApiParameter(
                name='date_debut',
                type=OpenApiTypes.DATE,
                location=OpenApiParameter.QUERY,
                description='Date de début pour les données journalières (format: YYYY-MM-DD)',
                required=False
            ),
            OpenApiParameter(
                name='date_fin',
                type=OpenApiTypes.DATE,
                location=OpenApiParameter.QUERY,
                description='Date de fin pour les données journalières (format: YYYY-MM-DD)',
                required=False
            ),
        ],
        responses={200: dict}
    )
    def get(self, request):
        date_debut = request.query_params.get('date_debut')
        date_fin = request.query_params.get('date_fin')

        # Filtres de date
        filters_kit = Q()
        filters_survey = Q()
        filters_paiement = Q()
        filters_support = Q()
        filters_proforma = Q()

        if date_debut:
            try:
                date_debut_obj = datetime.strptime(date_debut, '%Y-%m-%d').date()
                filters_kit &= Q(date_insertion__date__gte=date_debut_obj)
                filters_survey &= Q(date_insertion__date__gte=date_debut_obj)
                filters_paiement &= Q(date_insertion__date__gte=date_debut_obj)
                filters_support &= Q(date_insertion__date__gte=date_debut_obj)
                filters_proforma &= Q(date_insertion__date__gte=date_debut_obj)
            except ValueError:
                return Response(
                    {"error": "Format de date_debut invalide. Utilisez YYYY-MM-DD"},
                    status=status.HTTP_400_BAD_REQUEST
                )

        if date_fin:
            try:
                date_fin_obj = datetime.strptime(date_fin, '%Y-%m-%d').date()
                filters_kit &= Q(date_insertion__date__lte=date_fin_obj)
                filters_survey &= Q(date_insertion__date__lte=date_fin_obj)
                filters_paiement &= Q(date_insertion__date__lte=date_fin_obj)
                filters_support &= Q(date_insertion__date__lte=date_fin_obj)
                filters_proforma &= Q(date_insertion__date__lte=date_fin_obj)
            except ValueError:
                return Response(
                    {"error": "Format de date_fin invalide. Utilisez YYYY-MM-DD"},
                    status=status.HTTP_400_BAD_REQUEST
                )

        # 1. Kits vendus (actifs) - FILTRE PAR DATE (date_insertion)
        total_kits = StarlinkClientKitAbonnement.objects.filter(filters_kit, statut=1).count()

        # 2. Surveys réalisés - FILTRE PAR DATE
        total_surveys = starlink_survey.objects.filter(filters_survey).count()

        # 3. Installations (surveys avec is_pv_provisoire = 1) - FILTRE PAR DATE
        total_installations = starlink_survey.objects.filter(
            filters_survey, is_pv_provisoire=1
        ).count()

        # 4. Montant recouvré - FILTRE PAR DATE
        montant_stats = starlink_abonnement_paiement.objects.filter(
            filters_paiement
        ).aggregate(
            total=Sum('montant'),
            moyenne=Avg('montant')
        )

        # 5. Proformas traités - FILTRE PAR DATE
        total_proformas = starlink_proforma_client.objects.filter(filters_proforma).count()

        # 6. Abonnements activés - FILTRE PAR DATE (date_insertion)
        total_abonnements = StarlinkClientKitAbonnement.objects.filter(filters_kit, statut=1).count()

        # 7. Tickets support - FILTRE PAR DATE
        total_tickets = starlink_support_client_request.objects.filter(filters_support).count()

        # Statistiques journalières
        surveys_par_jour = list(starlink_survey.objects.filter(
            filters_survey
        ).annotate(
            jour=TruncDate('date_insertion')
        ).values('jour').annotate(
            nombre=Count('survey_id')
        ).order_by('jour'))

        installations_par_jour = list(starlink_survey.objects.filter(
            filters_survey, is_pv_provisoire=1
        ).annotate(
            jour=TruncDate('date_insertion')
        ).values('jour').annotate(
            nombre=Count('survey_id')
        ).order_by('jour'))

        paiements_par_jour = list(starlink_abonnement_paiement.objects.filter(
            filters_paiement
        ).annotate(
            jour=TruncDate('date_insertion')
        ).values('jour').annotate(
            nombre=Count('id'),
            montant_total=Sum('montant')
        ).order_by('jour'))

        proformas_par_jour = list(starlink_proforma_client.objects.filter(
            filters_proforma
        ).annotate(
            jour=TruncDate('date_insertion')
        ).values('jour').annotate(
            nombre=Count('id_proforma_client')
        ).order_by('jour'))

        tickets_par_jour = list(starlink_support_client_request.objects.filter(
            filters_support
        ).annotate(
            jour=TruncDate('date_insertion')
        ).values('jour').annotate(
            nombre=Count('id')
        ).order_by('jour'))

        # Calcul des moyennes journalières
        nb_jours = len(set([s['jour'] for s in surveys_par_jour] +
                          [p['jour'] for p in paiements_par_jour] +
                          [t['jour'] for t in tickets_par_jour]))

        data = {
            "statistiques_totales": {
                "kits_vendus": total_kits,
                "surveys_realises": total_surveys,
                "installations": total_installations,
                "montant_recouvre": montant_stats['total'] or 0,
                "proformas_traites": total_proformas,
                "abonnements_actives": total_abonnements,
                "tickets_support": total_tickets
            },
            "statistiques_moyennes": {
                "montant_moyen_paiement": round(montant_stats['moyenne'] or 0, 2),
                "surveys_par_jour": round(total_surveys / nb_jours, 2) if nb_jours > 0 else 0,
                "installations_par_jour": round(total_installations / nb_jours, 2) if nb_jours > 0 else 0,
                "proformas_par_jour": round(total_proformas / nb_jours, 2) if nb_jours > 0 else 0,
                "tickets_par_jour": round(total_tickets / nb_jours, 2) if nb_jours > 0 else 0
            },
            "statistiques_journalieres": {
                "surveys_par_jour": surveys_par_jour,
                "installations_par_jour": installations_par_jour,
                "paiements_par_jour": paiements_par_jour,
                "proformas_par_jour": proformas_par_jour,
                "tickets_par_jour": tickets_par_jour
            },
            "filtres_appliques": {
                "date_debut": date_debut,
                "date_fin": date_fin
            }
        }

        return Response(data, status=status.HTTP_200_OK)



class DashboardStatsDetailAPIView(APIView):
    """
    Endpoint pour les données détaillées avec filtres journaliers
    """

    @extend_schema(
        summary="Données détaillées du dashboard Starlink",
        description="""
        Retourne les données détaillées de chaque catégorie.

        IMPORTANT: Les filtres de date s'appliquent à TOUTES les données:
        - Kits vendus: FILTRE PAR DATE (date_insertion)
        - Surveys réalisés: FILTRE PAR DATE (date_survey)
        - Installations: FILTRE PAR DATE (date_insertion)
        - Paiements: FILTRE PAR DATE (date_insertion)
        - Proformas: FILTRE PAR DATE (date_insertion)
        - Abonnements activés: FILTRE PAR DATE (date_insertion)
        - Tickets support: FILTRE PAR DATE (date_insertion)
        """,
        parameters=[
            OpenApiParameter(
                name='date_debut',
                type=OpenApiTypes.DATE,
                location=OpenApiParameter.QUERY,
                description='Date de début pour les données journalières (format: YYYY-MM-DD)',
                required=False
            ),
            OpenApiParameter(
                name='date_fin',
                type=OpenApiTypes.DATE,
                location=OpenApiParameter.QUERY,
                description='Date de fin pour les données journalières (format: YYYY-MM-DD)',
                required=False
            ),
            OpenApiParameter(
                name='categorie',
                type=OpenApiTypes.STR,
                location=OpenApiParameter.QUERY,
                description='Catégorie spécifique (kits, surveys, installations, paiements, proformas, abonnements, tickets)',
                required=False
            ),
        ],
        responses={200: dict}
    )
    def get(self, request):
        date_debut = request.query_params.get('date_debut')
        date_fin = request.query_params.get('date_fin')
        categorie = request.query_params.get('categorie')

        # Filtres de date
        filters_kit = Q()
        filters_survey = Q()
        filters_paiement = Q()
        filters_support = Q()
        filters_proforma = Q()

        if date_debut:
            try:
                date_debut_obj = datetime.strptime(date_debut, '%Y-%m-%d').date()
                filters_kit &= Q(date_insertion__date__gte=date_debut_obj)
                filters_survey &= Q(date_insertion__date__gte=date_debut_obj)
                filters_paiement &= Q(date_insertion__date__gte=date_debut_obj)
                filters_support &= Q(date_insertion__date__gte=date_debut_obj)
                filters_proforma &= Q(date_insertion__date__gte=date_debut_obj)
            except ValueError:
                return Response(
                    {"error": "Format de date_debut invalide. Utilisez YYYY-MM-DD"},
                    status=status.HTTP_400_BAD_REQUEST
                )

        if date_fin:
            try:
                date_fin_obj = datetime.strptime(date_fin, '%Y-%m-%d').date()
                filters_kit &= Q(date_insertion__date__lte=date_fin_obj)
                filters_survey &= Q(date_insertion__date__lte=date_fin_obj)
                filters_paiement &= Q(date_insertion__date__lte=date_fin_obj)
                filters_support &= Q(date_insertion__date__lte=date_fin_obj)
                filters_proforma &= Q(date_insertion__date__lte=date_fin_obj)
            except ValueError:
                return Response(
                    {"error": "Format de date_fin invalide. Utilisez YYYY-MM-DD"},
                    status=status.HTTP_400_BAD_REQUEST
                )

        data = {}

        # Si une catégorie spécifique est demandée
        if categorie:
            if categorie == 'kits':
                # FILTRE PAR DATE (date_insertion)
                kits = StarlinkClientKitAbonnement.objects.filter(filters_kit, statut=1).values(
                    'id', 'code_client', 'service_line', 'site',
                    'type_kit__nom', 'type_abonnement__description', 'date_insertion'
                )
                data['kits_vendus'] = list(kits)

            elif categorie == 'surveys':
                # FILTRE PAR DATE - Retourne toutes les colonnes
                surveys = starlink_survey.objects.filter(filters_survey).values(
                    'survey_id', 'date_survey', 'date_insertion', 'nom_client', 'code_client',
                    'site', 'adresse_site', 'personne_contact', 'telephone', 'adresse_email',
                    'heure_arrive', 'heure_debut', 'heure_fin', 'heure_depart',
                    'latitude', 'longitude', 'visibilite_id', 'travail_id',
                    'province_id', 'commune_id', 'zone_id', 'colline_id',
                    'emplacement_id', 'id_json', 'obtacle_trouve_id', 'travaux_id',
                    'raison_migration_starlink_id', 'fournisseur_id', 'technologie_utilise_id',
                    'obtacle_id', 'securite_id', 'acces_dispose_id',
                    'autre_visibilite', 'autre_emplacement', 'autre_obtacle', 'source_alimentaire',
                    'autre_securite', 'autre_travaux', 'autre_technologie_utiliser', 'bande_passante',
                    'autre_migre_starlink', 'autre_chemin_cable', 'autre_utilisation_prive', 'observation',
                    'hauteur_approximative', 'presence_animaux', 'incident', 'connexion_actuel',
                    'reseau_wifi', 'ref_existe', 'is_pv_provisoire', 'chemin_cable', 'nombre_appareil',
                    'deviceid', 'reference_commande', 'animal', 'incident_description',
                    'photo_site', 'path_signature'
                )
                data['surveys'] = list(surveys)

            elif categorie == 'installations':
                # FILTRE PAR DATE - Retourne toutes les colonnes
                installations = starlink_survey.objects.filter(
                    filters_survey, is_pv_provisoire=1
                ).values(
                    'survey_id', 'date_survey', 'date_insertion', 'nom_client', 'code_client',
                    'site', 'adresse_site', 'personne_contact', 'telephone', 'adresse_email',
                    'heure_arrive', 'heure_debut', 'heure_fin', 'heure_depart',
                    'latitude', 'longitude', 'visibilite_id', 'travail_id',
                    'province_id', 'commune_id', 'zone_id', 'colline_id',
                    'emplacement_id', 'id_json', 'obtacle_trouve_id', 'travaux_id',
                    'raison_migration_starlink_id', 'fournisseur_id', 'technologie_utilise_id',
                    'obtacle_id', 'securite_id', 'acces_dispose_id',
                    'autre_visibilite', 'autre_emplacement', 'autre_obtacle', 'source_alimentaire',
                    'autre_securite', 'autre_travaux', 'autre_technologie_utiliser', 'bande_passante',
                    'autre_migre_starlink', 'autre_chemin_cable', 'autre_utilisation_prive', 'observation',
                    'hauteur_approximative', 'presence_animaux', 'incident', 'connexion_actuel',
                    'reseau_wifi', 'ref_existe', 'is_pv_provisoire', 'chemin_cable', 'nombre_appareil',
                    'deviceid', 'reference_commande', 'animal', 'incident_description',
                    'photo_site', 'path_signature'
                )
                data['installations'] = list(installations)

            elif categorie == 'paiements':
                # FILTRE PAR DATE
                paiements = starlink_abonnement_paiement.objects.filter(
                    filters_paiement
                ).values(
                    'id', 'date_insertion', 'code_client', 'montant',
                    'commentaire', 'statut_validation_paiement_id__description'
                )
                data['paiements'] = list(paiements)

            elif categorie == 'proformas':
                # FILTRE PAR DATE
                proformas = starlink_proforma_client.objects.filter(
                    filters_proforma
                ).values(
                    'id_proforma_client', 'date_insertion', 'nom_client',
                    'reference_proforma', 'telephone_client', 'email_client', 'proforma_type'
                )
                data['proformas'] = list(proformas)

            elif categorie == 'abonnements':
                # FILTRE PAR DATE (date_insertion)
                abonnements = StarlinkClientKitAbonnement.objects.filter(filters_kit, statut=1).values(
                    'id', 'code_client', 'service_line', 'site',
                    'type_abonnement__description', 'client_id__nom', 'date_insertion'
                )
                data['abonnements'] = list(abonnements)

            elif categorie == 'tickets':
                # FILTRE PAR DATE
                tickets = starlink_support_client_request.objects.filter(
                    filters_support
                ).values(
                    'id', 'date_contact', 'date_insertion', 'client_id__nom',
                    'appel_canal_id__description', 'statut__description'
                )
                data['tickets'] = list(tickets)
            else:
                return Response(
                    {"error": "Catégorie invalide. Utilisez: kits, surveys, installations, paiements, proformas, abonnements, tickets"},
                    status=status.HTTP_400_BAD_REQUEST
                )
        else:
            # Retourner toutes les catégories
            # FILTRE PAR DATE (date_insertion)
            data['kits_vendus'] = list(StarlinkClientKitAbonnement.objects.filter(filters_kit, statut=1).values(
                'id', 'code_client', 'service_line', 'site',
                'type_kit__nom', 'type_abonnement__description', 'date_insertion'
            ))

            # FILTRE PAR DATE - Retourne toutes les colonnes
            data['surveys'] = list(starlink_survey.objects.filter(filters_survey).values(
                'survey_id', 'date_survey', 'date_insertion', 'nom_client', 'code_client',
                'site', 'adresse_site', 'personne_contact', 'telephone', 'adresse_email',
                'heure_arrive', 'heure_debut', 'heure_fin', 'heure_depart',
                'latitude', 'longitude', 'visibilite_id', 'travail_id',
                'province_id', 'commune_id', 'zone_id', 'colline_id',
                'emplacement_id', 'id_json', 'obtacle_trouve_id', 'travaux_id',
                'raison_migration_starlink_id', 'fournisseur_id', 'technologie_utilise_id',
                'obtacle_id', 'securite_id', 'acces_dispose_id',
                'autre_visibilite', 'autre_emplacement', 'autre_obtacle', 'source_alimentaire',
                'autre_securite', 'autre_travaux', 'autre_technologie_utiliser', 'bande_passante',
                'autre_migre_starlink', 'autre_chemin_cable', 'autre_utilisation_prive', 'observation',
                'hauteur_approximative', 'presence_animaux', 'incident', 'connexion_actuel',
                'reseau_wifi', 'ref_existe', 'is_pv_provisoire', 'chemin_cable', 'nombre_appareil',
                'deviceid', 'reference_commande', 'animal', 'incident_description',
                'photo_site', 'path_signature'
            ))

            # FILTRE PAR DATE - Retourne toutes les colonnes
            data['installations'] = list(starlink_survey.objects.filter(
                filters_survey, is_pv_provisoire=1
            ).values(
                'survey_id', 'date_survey', 'date_insertion', 'nom_client', 'code_client',
                'site', 'adresse_site', 'personne_contact', 'telephone', 'adresse_email',
                'heure_arrive', 'heure_debut', 'heure_fin', 'heure_depart',
                'latitude', 'longitude', 'visibilite_id', 'travail_id',
                'province_id', 'commune_id', 'zone_id', 'colline_id',
                'emplacement_id', 'id_json', 'obtacle_trouve_id', 'travaux_id',
                'raison_migration_starlink_id', 'fournisseur_id', 'technologie_utilise_id',
                'obtacle_id', 'securite_id', 'acces_dispose_id',
                'autre_visibilite', 'autre_emplacement', 'autre_obtacle', 'source_alimentaire',
                'autre_securite', 'autre_travaux', 'autre_technologie_utiliser', 'bande_passante',
                'autre_migre_starlink', 'autre_chemin_cable', 'autre_utilisation_prive', 'observation',
                'hauteur_approximative', 'presence_animaux', 'incident', 'connexion_actuel',
                'reseau_wifi', 'ref_existe', 'is_pv_provisoire', 'chemin_cable', 'nombre_appareil',
                'deviceid', 'reference_commande', 'animal', 'incident_description',
                'photo_site', 'path_signature'
            ))

            # FILTRE PAR DATE
            data['paiements'] = list(starlink_abonnement_paiement.objects.filter(
                filters_paiement
            ).values(
                'id', 'date_insertion', 'code_client', 'montant',
                'commentaire', 'statut_validation_paiement_id__description'
            ))

            # FILTRE PAR DATE
            data['proformas'] = list(starlink_proforma_client.objects.filter(
                filters_proforma
            ).values(
                'id_proforma_client', 'date_insertion', 'nom_client',
                'reference_proforma', 'telephone_client', 'email_client', 'proforma_type'
            ))

            # FILTRE PAR DATE (date_insertion)
            data['abonnements'] = list(StarlinkClientKitAbonnement.objects.filter(filters_kit, statut=1).values(
                'id', 'code_client', 'service_line', 'site',
                'type_abonnement__description', 'client_id__nom', 'date_insertion'
            ))

            # FILTRE PAR DATE
            data['tickets'] = list(starlink_support_client_request.objects.filter(
                filters_support
            ).values(
                'id', 'date_contact', 'date_insertion', 'client_id__nom',
                'appel_canal_id__description', 'statut__description'
            ))

        data['filtres_appliques'] = {
            "date_debut": date_debut,
            "date_fin": date_fin,
            "categorie": categorie
        }

        data['nombre_resultats'] = {
            key: len(value) for key, value in data.items()
            if isinstance(value, list)
        }

        return Response(data, status=status.HTTP_200_OK)




class StarlinkDeclarationAnalyticsAPIView(APIView):
    """
    API d'analytics centralisée pour analyser les déclarations Starlink et leurs réponses
    Utilisée pour alimenter un dashboard de monitoring (tickets/support)

    Endpoint: GET /starlink-dashboard/analytics
    """

    @extend_schema(
        summary="Analytics centralisées des déclarations Starlink",
        description="""
        Analyse complète des déclarations Starlink et leurs réponses pour le dashboard de monitoring.

        Retourne:
        - KPIs globaux: total, pending, in_progress, resolved, resolution_rate, avg_response_time
        - Tendance 7 jours: évolution des créations, résolutions, en cours
        - Distribution des statuts: répartition par catégorie
        - Performance agents: statistiques par agent/gestionnaire

        Sources de données:
        - starlink_declaration: tickets/demandes de support
        - starlink_declaration_reponse: réponses des agents
        - starlink_declaration_statut: référentiel des statuts
        - admin_user_new: information des agents
        """,
        responses={
            200: StarlinkAnalyticsSerializer(),
            500: {'type': 'object', 'properties': {'error': {'type': 'string'}}}
        }
    )
    def get(self, request):
        """
        Retourne les analytics complètes des déclarations
        """
        try:
            # Calculer tous les analytics
            kpis = StarlinkAnalyticsService.calculate_kpis()
            trend_7_days = StarlinkAnalyticsService.calculate_trend_7_days()
            status_distribution = StarlinkAnalyticsService.calculate_status_distribution()
            agent_performance = StarlinkAnalyticsService.calculate_agent_performance()

            # Construire la réponse
            analytics_data = {
                'kpis': kpis,
                'trend_7_days': trend_7_days,
                'status_distribution': status_distribution,
                'agent_performance': agent_performance
            }

            # Valider avec le serializer
            serializer = StarlinkAnalyticsSerializer(analytics_data)

            return Response(serializer.data, status=status.HTTP_200_OK)

        except Exception as e:
            logger.error(f"Erreur lors du calcul des analytics: {str(e)}")
            return Response(
                {'error': f'Erreur lors du calcul des analytics: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

