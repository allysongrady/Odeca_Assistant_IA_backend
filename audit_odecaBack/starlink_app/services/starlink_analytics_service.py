"""
Service pour générer les analytics centralisées des déclarations Starlink
Utilisé pour alimenter le dashboard de monitoring (tickets/support)
"""
import logging
from datetime import timedelta
from django.db.models import Count, Avg, F, ExpressionWrapper, DurationField
from django.utils import timezone

from starlink_app.modules.starlink_declaration.models import (
    StarlinkDeclaration
)
from starlink_app.modules.starlink_declaration_reponse.models import (
    StarlinkDeclarationReponse
)
from starlink_app.modules.starlink_declaration_statut.models import (
    StarlinkDeclarationStatut
)
from gestionUtilisateur.modules.admin_user.models import admin_user_new

logger = logging.getLogger(__name__)


class StarlinkAnalyticsService:
    """Service centralisé pour les analytics de déclarations"""

    @staticmethod
    def get_statut_id(description):
        """
        Récupère l'ID d'un statut par sa description
        Cherche de façon case-insensitive
        """
        try:
            statut = StarlinkDeclarationStatut.objects.get(
                description__icontains=description
            )
            return statut.id
        except StarlinkDeclarationStatut.DoesNotExist:
            logger.warning("Statut '%s' non trouvé", description)
            return None

    @staticmethod
    def get_all_statuts():
        """Retourne un mapping de tous les statuts : {id: description}"""
        return {
            s.id: s.description
            for s in StarlinkDeclarationStatut.objects.all()
        }

    @staticmethod
    def calculate_kpis():
        """
        Calcule les KPIs globaux de déclarations

        Returns:
            dict: {
                'total_declarations': int,
                'pending': int,
                'in_progress': int,
                'resolved': int,
                'resolution_rate': float (0-100),
                'avg_response_time': str (format 'Xh Ym')
            }
        """
        try:
            # Récupérer les statuts
            statuts = StarlinkAnalyticsService.get_all_statuts()

            # Compter par statut
            total_declarations = StarlinkDeclaration.objects.count()

            # Chercher les statuts pertinents
            pending_count = 0
            in_progress_count = 0
            resolved_count = 0

            for statut_id, description in statuts.items():
                count = StarlinkDeclaration.objects.filter(
                    declaration_statut_id=statut_id
                ).count()

                desc_lower = description.lower()
                if 'attente' in desc_lower or 'pending' in desc_lower:
                    pending_count += count
                elif ('cours' in desc_lower or 'progress' in desc_lower or
                      'en cours' in desc_lower):
                    in_progress_count += count
                elif ('résolu' in desc_lower or 'fermé' in desc_lower or
                      'resolved' in desc_lower or 'closed' in desc_lower):
                    resolved_count += count

            # Taux de résolution
            resolution_rate = 0
            if total_declarations > 0:
                resolution_rate = round(
                    (resolved_count / total_declarations) * 100, 2
                )

            # Temps moyen de réponse
            avg_response_time = (
                StarlinkAnalyticsService._calculate_avg_response_time()
            )

            return {
                'total_declarations': total_declarations,
                'pending': pending_count,
                'in_progress': in_progress_count,
                'resolved': resolved_count,
                'resolution_rate': resolution_rate,
                'avg_response_time': avg_response_time
            }
        except Exception as e:
            logger.error("Erreur calcul des KPIs: %s", str(e))
            return {
                'total_declarations': 0,
                'pending': 0,
                'in_progress': 0,
                'resolved': 0,
                'resolution_rate': 0,
                'avg_response_time': "0h 0m"
            }

    @staticmethod
    def _calculate_avg_response_time():
        """
        Calcule le temps moyen entre création d'une déclaration
        et sa première réponse

        Returns:
            str: Format "Xh Ym"
        """
        try:
            # Pour chaque déclaration avec réponses, calculer le délai
            declarations_with_responses = (
                StarlinkDeclaration.objects.filter(
                    reponses__isnull=False
                ).annotate(
                    first_response_time=ExpressionWrapper(
                        F('reponses__date_reponse') - F('date_creation'),
                        output_field=DurationField()
                    )
                )
            )

            # Calculer la moyenne
            avg_timedelta = declarations_with_responses.aggregate(
                avg_duration=Avg('first_response_time')
            )['avg_duration']

            if avg_timedelta is None:
                return "0h 0m"

            # Convertir en heures et minutes
            total_seconds = int(avg_timedelta.total_seconds())
            hours = total_seconds // 3600
            minutes = (total_seconds % 3600) // 60

            return f"{hours}h {minutes}m"
        except Exception as e:
            logger.error("Erreur calcul temps réponse: %s", str(e))
            return "0h 0m"

    @staticmethod
    def calculate_trend_7_days():
        """
        Calcule l'évolution sur 7 jours : créées, résolues, en cours

        Returns:
            dict: {
                'categories': ['Lun', 'Mar', ...],
                'created': [12, 20, ...],
                'resolved': [8, 15, ...],
                'in_progress': [4, 5, ...]
            }
        """
        try:
            today = timezone.now().date()
            # Lundi de la semaine
            monday = today - timedelta(days=today.weekday())

            # Récupérer les statuts
            statuts = StarlinkAnalyticsService.get_all_statuts()
            resolved_statut_ids = []
            for statut_id, description in statuts.items():
                desc_lower = description.lower()
                if ('résolu' in desc_lower or 'fermé' in desc_lower or
                    'resolved' in desc_lower):
                    resolved_statut_ids.append(statut_id)

            categories = ['Lun', 'Mar', 'Mer', 'Jeu', 'Ven', 'Sam', 'Dim']
            created_data = []
            resolved_data = []
            in_progress_data = []

            for i in range(7):
                day = monday + timedelta(days=i)

                # Déclarations créées ce jour
                created_count = StarlinkDeclaration.objects.filter(
                    date_creation__date=day
                ).count()
                created_data.append(created_count)

                # Déclarations résolues ce jour
                resolved_count = StarlinkDeclaration.objects.filter(
                    date_creation__date__lte=day,
                    declaration_statut_id__in=resolved_statut_ids
                ).count()
                resolved_data.append(resolved_count)

                # Déclarations en cours ce jour
                in_progress_count = StarlinkDeclaration.objects.filter(
                    date_creation__date__lte=day
                ).exclude(
                    declaration_statut_id__in=resolved_statut_ids
                ).count()
                in_progress_data.append(in_progress_count)

            return {
                'categories': categories,
                'created': created_data,
                'resolved': resolved_data,
                'in_progress': in_progress_data
            }
        except Exception as e:
            logger.error("Erreur calcul trend 7 jours: %s", str(e))
            return {
                'categories': ['Lun', 'Mar', 'Mer', 'Jeu', 'Ven', 'Sam', 'Dim'],
                'created': [0] * 7,
                'resolved': [0] * 7,
                'in_progress': [0] * 7
            }

    @staticmethod
    def calculate_status_distribution():
        """
        Calcule la distribution par statut

        Returns:
            dict: {'pending': int, 'in_progress': int, 'resolved': int}
        """
        try:
            statuts = StarlinkAnalyticsService.get_all_statuts()

            pending = 0
            in_progress = 0
            resolved = 0

            for statut_id, description in statuts.items():
                count = StarlinkDeclaration.objects.filter(
                    declaration_statut_id=statut_id
                ).count()

                desc_lower = description.lower()
                if 'attente' in desc_lower or 'pending' in desc_lower:
                    pending += count
                elif ('cours' in desc_lower or 'progress' in desc_lower or
                      'en cours' in desc_lower):
                    in_progress += count
                elif ('résolu' in desc_lower or 'fermé' in desc_lower or
                      'resolved' in desc_lower):
                    resolved += count

            return {
                'pending': pending,
                'in_progress': in_progress,
                'resolved': resolved
            }
        except Exception as e:
            logger.error("Erreur calcul distribution: %s", str(e))
            return {'pending': 0, 'in_progress': 0, 'resolved': 0}

    @staticmethod
    def calculate_agent_performance():
        """
        Calcule les stats de performance par agent

        Returns:
            list: [
                {
                    'agent_name': str,
                    'tickets': int (nombre réponses données),
                    'percentage': float (% du total),
                    'resolution_rate': float (% de déclarations résolues)
                },
                ...
            ]
        """
        try:
            # Récupérer les réponses par agent
            agent_stats = (
                StarlinkDeclarationReponse.objects.filter(
                    user_id__isnull=False
                ).values('user_id').annotate(
                    response_count=Count('id')
                ).order_by('-response_count')
            )

            total_responses = sum(
                stat['response_count'] for stat in agent_stats
            )

            # Récupérer les statuts résolus
            statuts = StarlinkAnalyticsService.get_all_statuts()
            resolved_statut_ids = [
                statut_id for statut_id, description in statuts.items()
                if ('résolu' in description.lower() or
                    'fermé' in description.lower() or
                    'resolved' in description.lower())
            ]

            agents_data = []
            for stat in agent_stats:
                user_id = stat['user_id']
                response_count = stat['response_count']

                # Récupérer l'agent
                try:
                    agent = admin_user_new.objects.get(admin_id=user_id)
                    if agent.prenom and agent.nom:
                        agent_name = f"{agent.prenom} {agent.nom[0]}."
                    else:
                        agent_name = f"Agent {user_id}"
                except Exception:
                    agent_name = f"Agent {user_id}"

                # Calculer le taux de résolution pour cet agent
                declarations_handled = (
                    StarlinkDeclarationReponse.objects.filter(
                        user_id=user_id
                    ).values_list('declaration_id', flat=True).distinct()
                )

                resolved_handled = StarlinkDeclaration.objects.filter(
                    id__in=declarations_handled,
                    declaration_statut_id__in=resolved_statut_ids
                ).count()

                resolution_rate = 0
                if len(declarations_handled) > 0:
                    resolution_rate = round(
                        (resolved_handled / len(declarations_handled)) * 100,
                        2
                    )

                percentage = 0
                if total_responses > 0:
                    percentage = round(
                        (response_count / total_responses) * 100, 2
                    )

                agents_data.append({
                    'agent_name': agent_name,
                    'tickets': response_count,
                    'percentage': percentage,
                    'resolution_rate': resolution_rate
                })

            return agents_data
        except Exception as e:
            logger.error("Erreur calcul performance agents: %s", str(e))
            return []
