from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Count, Sum, Avg, Q
from django.db.models.functions import TruncDate
from datetime import datetime
from starlink_app.modules.starlink_client_kit_abonnement.models import StarlinkClientKitAbonnement
from starlink_app.modules.starlink_survey.models import starlink_survey
from starlink_app.modules.starlink_abonnement_paiement.models import starlink_abonnement_paiement
from starlink_app.modules.starlink_support_client_request.models import starlink_support_client_request
from starlink_app.modules.starlink_proforma_client.models import starlink_proforma_client
from drf_spectacular.utils import extend_schema, OpenApiParameter
from drf_spectacular.types import OpenApiTypes


class DashboardStatsAggregateAPIView(APIView):
    
    @extend_schema(
        summary="Statistiques agrégées du dashboard Starlink",
        description="Retourne les statistiques totales, moyennes et journalières avec filtre de date",
        parameters=[
            OpenApiParameter(
                name='date_debut',
                type=OpenApiTypes.DATE,
                location=OpenApiParameter.QUERY,
                description='Date de début (format: YYYY-MM-DD)',
                required=False
            ),
            OpenApiParameter(
                name='date_fin',
                type=OpenApiTypes.DATE,
                location=OpenApiParameter.QUERY,
                description='Date de fin (format: YYYY-MM-DD)',
                required=False
            ),
        ],
        responses={200: dict}
    )
    def get(self, request):
        date_debut = request.query_params.get('date_debut')
        date_fin = request.query_params.get('date_fin')
        
        # Filtres de date
        filters_survey = Q()
        filters_paiement = Q()
        filters_support = Q()
        filters_proforma = Q()
        
        if date_debut:
            try:
                date_debut_obj = datetime.strptime(date_debut, '%Y-%m-%d').date()
                filters_survey &= Q(date_survey__gte=date_debut_obj)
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
                filters_survey &= Q(date_survey__lte=date_fin_obj)
                filters_paiement &= Q(date_insertion__date__lte=date_fin_obj)
                filters_support &= Q(date_insertion__date__lte=date_fin_obj)
                filters_proforma &= Q(date_insertion__date__lte=date_fin_obj)
            except ValueError:
                return Response(
                    {"error": "Format de date_fin invalide. Utilisez YYYY-MM-DD"},
                    status=status.HTTP_400_BAD_REQUEST
                )
        
        # 1. Kits vendus (actifs)
        total_kits = StarlinkClientKitAbonnement.objects.filter(statut=1).count()
        
        # 2. Surveys réalisés
        total_surveys = starlink_survey.objects.filter(filters_survey).count()
        
        # 3. Installations (surveys avec is_pv_provisoire = 1)
        total_installations = starlink_survey.objects.filter(
            filters_survey, is_pv_provisoire=1
        ).count()
        
        # 4. Montant recouvré
        montant_stats = starlink_abonnement_paiement.objects.filter(
            filters_paiement
        ).aggregate(
            total=Sum('montant'),
            moyenne=Avg('montant')
        )
        
        # 5. Proformas traités
        total_proformas = starlink_proforma_client.objects.filter(filters_proforma).count()
        
        # 6. Abonnements activés
        total_abonnements = StarlinkClientKitAbonnement.objects.filter(statut=1).count()
        
        # 7. Tickets support
        total_tickets = starlink_support_client_request.objects.filter(filters_support).count()
        
        # Statistiques journalières
        surveys_par_jour = list(starlink_survey.objects.filter(
            filters_survey
        ).annotate(
            jour=TruncDate('date_survey')
        ).values('jour').annotate(
            nombre=Count('survey_id')
        ).order_by('jour'))
        
        installations_par_jour = list(starlink_survey.objects.filter(
            filters_survey, is_pv_provisoire=1
        ).annotate(
            jour=TruncDate('date_survey')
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
        description="Retourne les données détaillées de chaque catégorie avec filtre de date",
        parameters=[
            OpenApiParameter(
                name='date_debut',
                type=OpenApiTypes.DATE,
                location=OpenApiParameter.QUERY,
                description='Date de début (format: YYYY-MM-DD)',
                required=False
            ),
            OpenApiParameter(
                name='date_fin',
                type=OpenApiTypes.DATE,
                location=OpenApiParameter.QUERY,
                description='Date de fin (format: YYYY-MM-DD)',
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
        filters_survey = Q()
        filters_paiement = Q()
        filters_support = Q()
        filters_proforma = Q()
        
        if date_debut:
            try:
                date_debut_obj = datetime.strptime(date_debut, '%Y-%m-%d').date()
                filters_survey &= Q(date_survey__gte=date_debut_obj)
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
                filters_survey &= Q(date_survey__lte=date_fin_obj)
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
                kits = StarlinkClientKitAbonnement.objects.filter(statut=1).values(
                    'id', 'code_client', 'service_line', 'site', 
                    'type_kit__nom', 'type_abonnement__description'
                )
                data['kits_vendus'] = list(kits)
                
            elif categorie == 'surveys':
                surveys = starlink_survey.objects.filter(filters_survey).values(
                    'survey_id', 'date_survey', 'nom_client', 'code_client', 
                    'site', 'personne_contact', 'telephone'
                )
                data['surveys'] = list(surveys)
                
            elif categorie == 'installations':
                installations = starlink_survey.objects.filter(
                    filters_survey, is_pv_provisoire=1
                ).values(
                    'survey_id', 'date_survey', 'nom_client', 'code_client', 
                    'site', 'personne_contact', 'telephone'
                )
                data['installations'] = list(installations)
                
            elif categorie == 'paiements':
                paiements = starlink_abonnement_paiement.objects.filter(
                    filters_paiement
                ).values(
                    'id', 'date_insertion', 'code_client', 'montant', 
                    'commentaire', 'statut_validation_paiement_id__description'
                )
                data['paiements'] = list(paiements)
                
            elif categorie == 'proformas':
                proformas = starlink_proforma_client.objects.filter(
                    filters_proforma
                ).values(
                    'id_proforma_client', 'date_insertion', 'nom_client', 
                    'reference_proforma', 'telephone_client', 'email_client', 'proforma_type'
                )
                data['proformas'] = list(proformas)
                
            elif categorie == 'abonnements':
                abonnements = StarlinkClientKitAbonnement.objects.filter(statut=1).values(
                    'id', 'code_client', 'service_line', 'site', 
                    'type_abonnement__description', 'client_id__nom'
                )
                data['abonnements'] = list(abonnements)
                
            elif categorie == 'tickets':
                tickets = starlink_support_client_request.objects.filter(
                    filters_support
                ).values(
                    'id', 'date_contact', 'date_insertion', 'client_id__nom', 
                    'appel_canal_id__description', 'statut'
                )
                data['tickets'] = list(tickets)
            else:
                return Response(
                    {"error": "Catégorie invalide. Utilisez: kits, surveys, installations, paiements, proformas, abonnements, tickets"},
                    status=status.HTTP_400_BAD_REQUEST
                )
        else:
            # Retourner toutes les catégories
            data['kits_vendus'] = list(StarlinkClientKitAbonnement.objects.filter(statut=1).values(
                'id', 'code_client', 'service_line', 'site', 
                'type_kit__nom', 'type_abonnement__description'
            ))
            
            data['surveys'] = list(starlink_survey.objects.filter(filters_survey).values(
                'survey_id', 'date_survey', 'nom_client', 'code_client', 
                'site', 'personne_contact', 'telephone'
            ))
            
            data['installations'] = list(starlink_survey.objects.filter(
                filters_survey, is_pv_provisoire=1
            ).values(
                'survey_id', 'date_survey', 'nom_client', 'code_client', 
                'site', 'personne_contact', 'telephone'
            ))
            
            data['paiements'] = list(starlink_abonnement_paiement.objects.filter(
                filters_paiement
            ).values(
                'id', 'date_insertion', 'code_client', 'montant', 
                'commentaire', 'statut_validation_paiement_id__description'
            ))
            
            data['proformas'] = list(starlink_proforma_client.objects.filter(
                filters_proforma
            ).values(
                'id_proforma_client', 'date_insertion', 'nom_client', 
                'reference_proforma', 'telephone_client', 'email_client', 'proforma_type'
            ))
            
            data['abonnements'] = list(StarlinkClientKitAbonnement.objects.filter(statut=1).values(
                'id', 'code_client', 'service_line', 'site', 
                'type_abonnement__description', 'client_id__nom'
            ))
            
            data['tickets'] = list(starlink_support_client_request.objects.filter(
                filters_support
            ).values(
                'id', 'date_contact', 'date_insertion', 'client_id__nom', 
                'appel_canal_id__description', 'statut'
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
