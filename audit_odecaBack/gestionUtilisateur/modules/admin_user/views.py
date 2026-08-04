from .serialisers import *
# from gestionUtilisateur.models import *
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.hashers import check_password,make_password
from rest_framework_simplejwt.views import TokenObtainPairView
from django.core.mail import send_mail,EmailMultiAlternatives
from django.template.loader import render_to_string
from django.conf import settings
from mixin import DynamicExpandMixin
from rest_flex_fields.views import FlexFieldsModelViewSet
from django.db import transaction
from other_modules.email_config import *
from django.utils import timezone

from .filters import admin_userFilter
class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer

class AdminUserViewSet(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = admin_user_new.objects.all().order_by('nom')
    serializer_class_write= I_AdminUserSerializer2
    serializer_class_read= J_AdminUserSerializer2
    filterset_class = admin_userFilter
    search_fields = ['telephone','nom','prenom',"email_pro","log_in"]
    permit_list_expands = ['profil_id','fonction_id',"client_id"]

    # @transaction.atomic
    # def create(self, request, *args, **kwargs):
    #     try:
    #         user_ = admin_user_new.objects.filter(log_in=request.data.get('log_in')).first()
    #         if user_:
    #             return Response({"detail": "utilisateur avec cet adresse email existe deja"},status=status.HTTP_400_BAD_REQUEST)

    #         data = request.data.copy()
    #         pwd_generate= make_password(request.data.get('password'))
    #         data['password'] =pwd_generate
    #         data["is_active"] = True

    #         # Ajouter le fichier piece_justificatif s'il est fourni
    #         if 'piece_justificatif' in request.FILES:
    #             data['piece_justificatif'] = request.FILES.get('piece_justificatif')

    #         serializer = I_AdminUserSerializer2(data=data)
    #         serializer.is_valid(raise_exception=True)
    #         user_created = serializer.save()
            
    #         if user_created:

    #             if user_created['profil_id']==15:
    #                 lien_connexion='https://starlink.mediabox.bi/'
    #             else:
    #                 lien_connexion='https://prods.mediabox.bi:8040/'
                
                
                
    #             context = {
    #                 'SUBJECT':              'Création de votre compte',
    #                 'EMAIL':                data.get("email",None),      
    #                 'mot_de_passe_temporaire':pwd_generate,
    #                 'lien_connexion':lien_connexion,
    #                 'CC':                   [],                
    #                 'contact':              "(+257) 76 126 000",
    #                 'nom_utilisateur':      f"{data.get("nom","")} {data.get("prenom","")}",
    #                 'TEMPLATE':             'create_compte.html',
    #                 'ATTACHMENT':           None,      # Django File — supporté par send_email_auto
    #                 'YEAR':                 timezone.now().year,
    #             }
                
        

    #             try:
    #                 send_email_auto(context)
    #             except Exception as e:
    #                 print(f"[ERREUR EMAIL]: {e}")



    #         return Response({"detail": "utilisateur créé avec succès","data": serializer.data},status=status.HTTP_201_CREATED)

    #     except Exception as e:
    #         transaction.set_rollback(True)
    #         return Response(
    #             {"error": str(e)},
    #             status=status.HTTP_500_INTERNAL_SERVER_ERROR
    #         )

    @transaction.atomic
    def create(self, request, *args, **kwargs):
        try:
            # 1. Vérification si l'utilisateur existe déjà
            user_ = admin_user_new.objects.filter(log_in=request.data.get('log_in')).first()
            if user_:
                return Response(
                    {"detail": "Un utilisateur avec cette adresse email existe déjà"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            # 2. Préparation des données
            data = request.data.copy()
            raw_password = request.data.get('password')
            pwd_generate = make_password(raw_password)
            data['password'] = pwd_generate
            data["is_active"] = True

            # 3. Ajout du fichier piece_justificatif s'il est fourni
            if 'piece_justificatif' in request.FILES:
                data['piece_justificatif'] = request.FILES.get('piece_justificatif')

            # 4. Sauvegarde de l'utilisateur
            serializer = I_AdminUserSerializer2(data=data)
            serializer.is_valid(raise_exception=True)
            user_created = serializer.save()

            # 5. Envoi de l'email si l'utilisateur est créé
            if user_created:
                # Déterminer le lien de connexion selon le profil
                if user_created.profil_id == 15:
                    lien_connexion = 'https://starlink.mediabox.bi/'
                else:
                    lien_connexion = 'https://prods.mediabox.bi:8040/'

                # Construction du contexte pour l'email
                context = {
                    'SUBJECT': 'Bienvenue sur Starlink - Votre compte est prêt',
                    'nom_utilisateur': f"{data.get('nom', '')} {data.get('prenom', '')}".strip(),
                    'EMAIL': data.get('log_in', None),  # log_in est l'email
                    'mot_de_passe_temporaire': raw_password,  # Le mot de passe en clair pour l'email
                    'lien_connexion': lien_connexion,
                    'email_support': 'starlink_client_support@mediabox.bi',
                    'CONTACT': '(+257) 76 126 000',
                    'YEAR': timezone.now().year,
                }

                # Envoi de l'email
                try:
                    send_email_auto(context) 
                except Exception as e:
                    # Log l'erreur mais ne bloque pas la création
                    print(f"[ERREUR ENVOI EMAIL]: {e}")
                    # Optionnel : ajouter une notification interne

            # 6. Réponse de succès
            return Response(
                {
                    "detail": "Utilisateur créé avec succès",
                    "data": serializer.data
                },
                status=status.HTTP_201_CREATED
            )

        except Exception as e:
            transaction.set_rollback(True)
            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    def partial_update(self, request, *args, **kwargs):
        admin_id = request.data.get("admin_id")
        a_password = request.data.get("a_password")
        n_password = request.data.get("n_password")

        # --- CHANGEMENT DE MOT DE PASSE ---
        if admin_id and n_password:
            try:
                user = admin_user_new.objects.get(admin_id=admin_id)

                # Vérifier l'ancien mot de passe
                if not check_password(a_password, user.password):
                    return Response(
                        {"detail": "Ancien mot de passe incorrect"},
                        status=status.HTTP_400_BAD_REQUEST
                    )

                # Mettre à jour le mot de passe
                user.password = make_password(n_password)
                user.save()

                return Response(
                    {"detail": "Mot de passe modifié avec succès"},
                    status=status.HTTP_200_OK
                )

            except admin_user_new.DoesNotExist:
                return Response(
                    {"detail": "Utilisateur non trouvé"},
                    status=status.HTTP_404_NOT_FOUND
                )

            except Exception as e:
                return Response(
                    {"detail": "Erreur lors du changement de mot de passe", "error": str(e)},
                    status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )

        # --- MISE À JOUR NORMALE ---
        user = self.get_object()

        serializer = I_AdminUserSerializer2(user, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data, status=status.HTTP_200_OK)



@api_view(['POST'])
def insert_admin_user(request):
    try:
        data = request.data.copy()

        # Vérification si le login ou l’email existe déjà
        if admin_user_new.objects.filter(log_in=data.get('log_in')).exists():
            return Response(
                {"error": "Ce nom d'utilisateur existe déjà."},
                status=status.HTTP_400_BAD_REQUEST
            )

        if admin_user_new.objects.filter(email_pro=data.get('email_pro')).exists():
            return Response(
                {"error": "Cet email est déjà utilisé."},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Hash du mot de passe
        if 'password' in data and data['password']:
            data['password'] = make_password(data['password'])
        else:
            return Response(
                {"error": "Le mot de passe est obligatoire."},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = I_AdminUserSerializer2(data=data)
        if serializer.is_valid():
            user = serializer.save(is_active=True)

            return Response(
                {
                    "message": "Utilisateur créé avec succès.",
                    "user": serializer.data
                },
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    except Exception as e:
        print(f"[INSERT_ADMIN_USER ERROR] {e}")
        return Response(
            {"error": str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )



@api_view(['PUT', 'PATCH', 'DELETE'])
def admin_user_delete_update(request, pk):
    try:
        try:
            user = admin_user_new.objects.get(admin_id=pk)
        except admin_user_new.DoesNotExist:
            return Response({'error': 'Utilisateur non trouvé.'}, status=status.HTTP_404_NOT_FOUND)

        if request.method in ['PUT', 'PATCH']:
            serializer = I_AdminUserSerializer2(user, data=request.data, partial=(request.method=='PATCH'))
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        elif request.method == 'DELETE':
            user.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)



@api_view(['PATCH'])
def change_password_admin(request):
    try:
        _A_PASS_WORD=request.data.get('A_PASSWORD')
        _N_PASS_WORD=request.data.get('N_PASSWORD')
        _ADMIN_ID=request.data.get("admin_id")

        user = admin_user_new.objects.get(admin_id=_ADMIN_ID)
    except admin_user_new.DoesNotExist:
        return Response({"errors": "Utilisateur non trouve"},status=status.HTTP_404_NOT_FOUND)

    if not check_password(_A_PASS_WORD,user.password):
        return Response({"detail":" Ancien mot de passe incorrect "},status=status.HTTP_400_BAD_REQUEST)
    new_hashed_password = make_password(_N_PASS_WORD)

    data={"password":new_hashed_password}
    serializer = I_AdminUserSerializer2(user, data=data ,partial=True)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['PATCH'])
def update_admin_user_client(request):
    """
    Met à jour le client_id et/ou piece_justificatif d'un utilisateur admin.
    Paramètres attendus:
    - user_id (obligatoire): ID de l'utilisateur à mettre à jour
    - client_id (optionnel): ID du client Starlink à associer
    - piece_justificatif (optionnel): Fichier de pièce justificative
    """
    try:
        user_id = request.data.get('user_id')

        if not user_id:
            return Response(
                {"error": "Le paramètre 'user_id' est obligatoire"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Récupérer l'utilisateur
        try:
            user = admin_user_new.objects.get(admin_id=user_id)
        except admin_user_new.DoesNotExist:
            return Response(
                {"error": "Utilisateur non trouvé"},
                status=status.HTTP_404_NOT_FOUND
            )

        # Préparer les données à mettre à jour
        data = {}

        # Vérifier si client_id est fourni
        if 'client_id' in request.data:
            data['client_id'] = request.data.get('client_id')

        # Vérifier si piece_justificatif est fourni
        if 'piece_justificatif' in request.FILES:
            data['piece_justificatif'] = request.FILES.get('piece_justificatif')

        # Vérifier qu'au moins un champ est fourni
        if not data:
            return Response(
                {"error": "Aucun champ à mettre à jour (client_id ou piece_justificatif requis)"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Mettre à jour l'utilisateur
        serializer = I_AdminUserSerializer2(user, data=data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(
            {
                "message": "Utilisateur mis à jour avec succès",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )

    except Exception as e:
        return Response(
            {"error": f"Erreur lors de la mise à jour: {str(e)}"},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
