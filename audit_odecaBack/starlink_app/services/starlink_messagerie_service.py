from django.db import transaction
from django.utils import timezone
from django.db.models import Q
from django.conf import settings
from django.core.files.storage import default_storage
from django.core.files.base import ContentFile
import logging
import os
from datetime import datetime

from ..modules.starlink_messagerie.models import StarlinkMessagerie, StarlinkMessagerieCibles
from ..modules.starlink_client.models import StarlinkClient
from ..modules.starlink_client_kit_abonnement.models import StarlinkClientKitAbonnement
from other_modules.email_config import send_email_auto

logger = logging.getLogger(__name__)


class StarlinkMessagerieService:
    """Service pour gérer l'envoi de messages aux clients Starlink"""
    
    @staticmethod
    def save_document(document_file):
        """
        Sauvegarde un fichier document et retourne le chemin complet avec media/
        
        Args:
            document_file: Fichier uploadé
            
        Returns:
            str: Chemin complet du fichier sauvegardé (avec media/)
        """
        if not document_file:
            return None
            
        try:
            # Créer un nom de fichier unique avec timestamp
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            file_extension = os.path.splitext(document_file.name)[1]
            filename = f"messagerie_{timestamp}_{document_file.name}"
            
            # Chemin de destination relatif
            file_path = f"messagerie/documents/{filename}"
            
            # Sauvegarder le fichier
            saved_path = default_storage.save(file_path, ContentFile(document_file.read()))
            
            # Retourner le chemin complet avec media/
            full_path = f"media/{saved_path}"
            
            logger.info(f"Document sauvegardé: {full_path}")
            return full_path
            
        except Exception as e:
            logger.error(f"Erreur lors de la sauvegarde du document: {e}")
            return None

    @staticmethod    
    @staticmethod
    def get_clients_by_criteria(kits_cibles=None, abonnements_cibles=None, nature_client_cibles=None):
        """
        Récupère les clients selon les critères spécifiés
        
        Args:
            kits_cibles: Liste des IDs de type_client
            abonnements_cibles: Liste des IDs de type_abonnement
            nature_client_cibles: Liste des IDs de nature_client
            
        Returns:
            QuerySet des clients uniques correspondant aux critères
        """
        # Si aucun critère n'est fourni, retourner TOUS les clients
        if not kits_cibles and not abonnements_cibles and not nature_client_cibles:
            clients = StarlinkClient.objects.filter(
                email__isnull=False,
                email__gt=''  # Email non vide
            ).select_related('nature_client_id', 'type_client').distinct()
            return clients
        
        clients_query = Q()
        
        # Filtrage par type de client
        if kits_cibles:
            clients_query |= Q(type_client__in=kits_cibles)
        
        # Filtrage par nature de client
        if nature_client_cibles:
            clients_query |= Q(nature_client_id__in=nature_client_cibles)
        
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
        ).select_related('nature_client_id', 'type_client').distinct()
        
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
            # Récupérer l'utilisateur auteur depuis le payload (déjà validé)
            auteur_final = None
            if 'auteur_id' in data and data['auteur_id']:
                from django.contrib.auth import get_user_model
                User = get_user_model()
                # Utiliser admin_id car le modèle User personnalisé utilise admin_id comme clé primaire
                auteur_final = User.objects.get(admin_id=data['auteur_id'])
            
            # Sauvegarder le document si fourni
            document_path = None
            if 'document' in data and data['document']:
                document_path = StarlinkMessagerieService.save_document(data['document'])
            
            # Créer le message principal
            message = StarlinkMessagerie.objects.create(
                objet=data['objet'],
                contenu=data['contenu'],
                nature=data.get('nature'),
                priorite=data.get('priorite', 'normale'),
                path=document_path,  # Seulement le chemin du document (si fourni)
                statut='programme',
                nom_expediteur=data.get('nom_expediteur', 'Starlink Support'),
                email_expediteur=data.get('email_expediteur', settings.EMAIL_HOST_USER),
                auteur=auteur_final
            )
            
            # Récupérer les clients selon les critères
            clients = StarlinkMessagerieService.get_clients_by_criteria(
                kits_cibles=data.get('kits_cibles', []),
                abonnements_cibles=data.get('abonnements_cibles', []),
                nature_client_cibles=data.get('nature_client_cibles', [])
            )
            
            logger.info(f"Critères de filtrage: kits={data.get('kits_cibles')}, abonnements={data.get('abonnements_cibles')}, nature_client={data.get('nature_client_cibles')}")
            logger.info(f"Nombre de clients trouvés: {clients.count()}")
            
            if not clients.exists():
                message.statut = 'echec'
                message.save()
                logger.warning("Aucun client trouvé avec les critères spécifiés")
                return {
                    'success': False,
                    'message': 'Aucun client trouvé avec les critères spécifiés',
                    'message_id': message.id,
                    'total_clients': 0,
                    'envoyes': 0,
                    'echecs': 0
                }
            
            # Créer les entrées de cibles avec leur nature_client
            cibles_to_create = []
            for client in clients:
                logger.info(f"Ajout client {client.id} ({client.nom}) aux cibles")
                
                # Récupérer l'ID de la nature_client (pas l'objet)
                nature_client_id = None
                if hasattr(client, 'nature_client_id') and client.nature_client_id:
                    # Si c'est un objet ForeignKey, récupérer son ID
                    if hasattr(client.nature_client_id, 'id'):
                        nature_client_id = client.nature_client_id.id
                    else:
                        # Si c'est déjà un ID
                        nature_client_id = client.nature_client_id
                
                cibles_to_create.append(
                    StarlinkMessagerieCibles(
                        message=message,
                        type_cible='client',
                        cible_id=client.id,
                        statut_envoi='non_envoye',
                        nature_client_id=nature_client_id  # Utiliser l'ID, pas l'objet
                    )
                )
            
            logger.info(f"Création de {len(cibles_to_create)} cibles")
            created_cibles = StarlinkMessagerieCibles.objects.bulk_create(cibles_to_create)
            logger.info(f"Cibles créées: {len(created_cibles)}")
            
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
                'echecs': result['echecs'],
                'document_path': document_path  # Retourner le chemin du document (ou null)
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
        LOGIQUE CORRIGÉE: Envoie UN email à chaque email de test, pas un par client
        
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
        
        if total_clients == 0:
            return {
                'total_clients': 0,
                'envoyes': 0,
                'echecs': 0
            }
        
        # LOGIQUE CORRIGÉE: Envoyer UN email à chaque email de test
        # au lieu d'un email par client trouvé
        
        # Récupérer les infos du premier client pour le contexte
        try:
            first_cible = cibles.first()
            first_client = StarlinkClient.objects.get(id=first_cible.cible_id)
        except (StarlinkClient.DoesNotExist, AttributeError):
            first_client = type('obj', (object,), {
                'nom': 'Client Test',
                'code': 'TEST001'
            })
        
        # Envoyer UN email à chaque email de test
        for i, email_test in enumerate(emails_test):
            try:
                # Préparer le contexte pour l'email
                context = {
                    'SUBJECT': message.objet,
                    'EMAIL': email_test,
                    'TEMPLATE': message.path or 'default_email.html',
                    'client_nom': first_client.nom or 'Client Test',
                    'client_code': getattr(first_client, 'code', 'TEST001'),
                    'message_contenu': message.contenu,
                    'expediteur_nom': message.nom_expediteur,
                    'priorite': message.priorite,
                    'nature': message.nature,
                    'total_clients_cibles': total_clients,  # Nombre total de clients ciblés
                }
                
                logger.info(f"Tentative d'envoi email à {email_test} avec contexte: {context}")
                
                # Envoyer l'email
                email_sent = send_email_auto(context)
                
                if email_sent:
                    envoyes += 1
                    logger.info(f"✅ Email envoyé avec succès à {email_test} (représentant {total_clients} clients ciblés)")
                else:
                    echecs += 1
                    logger.error(f"❌ Échec envoi email à {email_test}")
                
            except Exception as e:
                echecs += 1
                logger.error(f"❌ Erreur envoi email à {email_test}: {e}")
                import traceback
                logger.error(f"Traceback: {traceback.format_exc()}")
        
        # Marquer toutes les cibles comme "envoyées" pour les statistiques
        # si au moins un email de test a été envoyé avec succès
        if envoyes > 0:
            cibles.update(
                statut_envoi='envoye',
                date_envoi=timezone.now()
            )
        else:
            cibles.update(
                statut_envoi='echec',
                erreur='Aucun email de test n\'a pu être envoyé'
            )
        
        return {
            'total_clients': total_clients,
            'envoyes': envoyes,  # Nombre d'emails de test envoyés (max 4)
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