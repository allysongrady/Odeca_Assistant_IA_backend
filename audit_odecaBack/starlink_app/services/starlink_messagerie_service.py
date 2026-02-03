from django.db import transaction
from django.utils import timezone
from django.db.models import Q
from django.conf import settings
import logging

from ..modules.starlink_messagerie.models import StarlinkMessagerie, StarlinkMessagerieCibles
from ..modules.starlink_client.models import StarlinkClient
from ..modules.starlink_client_kit_abonnement.models import StarlinkClientKitAbonnement
from other_modules.email_config import send_email_auto

logger = logging.getLogger(__name__)


class StarlinkMessagerieService:
    """Service pour gérer l'envoi de messages aux clients Starlink"""
    
    @staticmethod
    def get_clients_by_criteria(kits_cibles=None, abonnements_cibles=None):
        """
        Récupère les clients selon les critères spécifiés
        
        Args:
            kits_cibles: Liste des IDs de type_client
            abonnements_cibles: Liste des IDs de type_abonnement
            
        Returns:
            QuerySet des clients uniques correspondant aux critères
        """
        clients_query = Q()
        
        # Filtrage par type de client
        if kits_cibles:
            clients_query |= Q(type_client__in=kits_cibles)
        
        # Filtrage par type d'abonnement via la table de liaison
        if abonnements_cibles:
            # Récupérer les client_ids depuis starlink_client_kit_abonnement
            client_ids_from_abonnements = StarlinkClientKitAbonnement.objects.filter(
                type_abonnement__in=abonnements_cibles,
                statut=1  # Seulement les abonnements actifs
            ).values_list('client_id', flat=True).distinct()
            
            clients_query |= Q(id__in=client_ids_from_abonnements)
        
        # Récupérer les clients uniques avec email valide
        clients = StarlinkClient.objects.filter(
            clients_query,
            email__isnull=False,
            email__gt=''  # Email non vide
        ).distinct()
        
        return clients
    
    @staticmethod
    @transaction.atomic
    def create_and_send_message(data, auteur=None):
        """
        Crée un message et l'envoie aux clients selon les critères
        
        Args:
            data: Dictionnaire contenant les données du message
            auteur: Utilisateur qui crée le message
            
        Returns:
            dict: Résultat de l'opération avec statistiques
        """
        try:
            # Créer le message principal
            message = StarlinkMessagerie.objects.create(
                objet=data['objet'],
                contenu=data['contenu'],
                nature=data.get('nature'),
                priorite=data.get('priorite', 'normale'),
                path=data.get('template_path'),
                statut='programme',
                nom_expediteur=data.get('nom_expediteur', 'Starlink Support'),
                email_expediteur=data.get('email_expediteur', settings.EMAIL_HOST_USER),
                auteur=auteur
            )
            
            # Récupérer les clients selon les critères
            clients = StarlinkMessagerieService.get_clients_by_criteria(
                kits_cibles=data.get('kits_cibles', []),
                abonnements_cibles=data.get('abonnements_cibles', [])
            )
            
            if not clients.exists():
                message.statut = 'echec'
                message.save()
                return {
                    'success': False,
                    'message': 'Aucun client trouvé avec les critères spécifiés',
                    'message_id': message.id,
                    'total_clients': 0,
                    'envoyes': 0,
                    'echecs': 0
                }
            
            # Créer les entrées de cibles
            cibles_to_create = []
            for client in clients:
                cibles_to_create.append(
                    StarlinkMessagerieCibles(
                        message=message,
                        type_cible='client',
                        cible_id=client.id,
                        statut_envoi='non_envoye'
                    )
                )
            
            StarlinkMessagerieCibles.objects.bulk_create(cibles_to_create)
            
            # Envoyer les emails
            result = StarlinkMessagerieService.send_emails_to_targets(message)
            
            # Mettre à jour le statut du message
            if result['envoyes'] > 0:
                message.statut = 'envoye'
                message.date_envoi = timezone.now()
            else:
                message.statut = 'echec'
            
            message.save()
            
            return {
                'success': True,
                'message': 'Message traité avec succès',
                'message_id': message.id,
                'total_clients': result['total_clients'],
                'envoyes': result['envoyes'],
                'echecs': result['echecs']
            }
            
        except Exception as e:
            logger.error(f"Erreur lors de la création/envoi du message: {e}")
            return {
                'success': False,
                'message': f'Erreur lors du traitement: {str(e)}',
                'message_id': None,
                'total_clients': 0,
                'envoyes': 0,
                'echecs': 0
            }
    
    @staticmethod
    def send_emails_to_targets(message):
        """
        Envoie les emails à toutes les cibles d'un message
        
        Args:
            message: Instance de StarlinkMessagerie
            
        Returns:
            dict: Statistiques d'envoi
        """
        cibles = StarlinkMessagerieCibles.objects.filter(
            message=message,
            statut_envoi='non_envoye'
        ).select_related('message')
        
        # EMAILS DE TEST - À REMPLACER PAR LA VRAIE LOGIQUE PLUS TARD
        emails_test = [
            'ericsson@mediabox.bi',
            'kaluje@biu.bi', 
            'chriscedrick4@gmail.com',
            'jeanluckashindi812@gmail.com'
        ]
        
        total_clients = cibles.count()
        envoyes = 0
        echecs = 0
        
        for i, cible in enumerate(cibles):
            try:
                # Récupérer les informations du client
                client = StarlinkClient.objects.get(id=cible.cible_id)
                
                # TEMPORAIRE: Utiliser un email de test au lieu du vrai email du client
                email_test = emails_test[i % len(emails_test)]  # Rotation des emails de test
                
                # VRAIE LOGIQUE (COMMENTÉE TEMPORAIREMENT)
                # if not client.email:
                #     cible.statut_envoi = 'echec'
                #     cible.erreur = 'Email client non disponible'
                #     cible.save()
                #     echecs += 1
                #     continue
                
                # Préparer le contexte pour l'email
                context = {
                    'SUBJECT': message.objet,
                    'EMAIL': email_test,  # TEMPORAIRE: Email de test
                    # 'EMAIL': client.email,  # VRAIE LOGIQUE (COMMENTÉE)
                    'TEMPLATE': message.path or 'default_email.html',
                    'client_nom': client.nom or 'Client',
                    'client_code': client.code,
                    'message_contenu': message.contenu,
                    'expediteur_nom': message.nom_expediteur,
                    'priorite': message.priorite,
                    'nature': message.nature,
                }
                
                # Marquer comme en cours
                cible.statut_envoi = 'en_cours'
                cible.save()
                
                # Envoyer l'email
                if send_email_auto(context):
                    cible.statut_envoi = 'envoye'
                    cible.date_envoi = timezone.now()
                    envoyes += 1
                    logger.info(f"Email envoyé avec succès à {email_test} (client: {client.nom})")
                else:
                    cible.statut_envoi = 'echec'
                    cible.erreur = 'Erreur lors de l\'envoi de l\'email'
                    echecs += 1
                    logger.error(f"Échec envoi email à {email_test} (client: {client.nom})")
                
                cible.save()
                
            except StarlinkClient.DoesNotExist:
                cible.statut_envoi = 'echec'
                cible.erreur = 'Client non trouvé'
                cible.save()
                echecs += 1
                logger.error(f"Client {cible.cible_id} non trouvé")
                
            except Exception as e:
                cible.statut_envoi = 'echec'
                cible.erreur = str(e)
                cible.save()
                echecs += 1
                logger.error(f"Erreur envoi email client {cible.cible_id}: {e}")
        
        return {
            'total_clients': total_clients,
            'envoyes': envoyes,
            'echecs': echecs
        }
    
    @staticmethod
    def get_message_statistics(message_id):
        """
        Récupère les statistiques d'envoi pour un message
        
        Args:
            message_id: ID du message
            
        Returns:
            dict: Statistiques détaillées
        """
        try:
            message = StarlinkMessagerie.objects.get(id=message_id)
            
            # Compter directement avec des requêtes simples
            from django.db import connection
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT 
                        COUNT(*) as total,
                        COUNT(CASE WHEN statut_envoi = 'envoye' THEN 1 END) as envoyes,
                        COUNT(CASE WHEN statut_envoi = 'echec' THEN 1 END) as echecs,
                        COUNT(CASE WHEN statut_envoi = 'en_cours' THEN 1 END) as en_cours,
                        COUNT(CASE WHEN statut_envoi = 'non_envoye' THEN 1 END) as non_envoyes
                    FROM starlink.starlink_messagerie_cibles 
                    WHERE message_id = %s
                """, [message_id])
                
                result = cursor.fetchone()
                
            stats = {
                'message_id': message_id,
                'objet': message.objet,
                'statut_message': message.statut,
                'date_creation': message.date_envoi,
                'total_cibles': result[0] if result else 0,
                'envoyes': result[1] if result else 0,
                'echecs': result[2] if result else 0,
                'en_cours': result[3] if result else 0,
                'non_envoyes': result[4] if result else 0,
            }
            
            return stats
            
        except StarlinkMessagerie.DoesNotExist:
            return None
        except Exception as e:
            logger.error(f"Erreur lors de la récupération des statistiques: {e}")
            return None