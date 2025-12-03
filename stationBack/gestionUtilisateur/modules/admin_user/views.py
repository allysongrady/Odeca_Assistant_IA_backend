from .serialisers import *
from gestionUtilisateur.models import *
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from adrf import viewsets
from asgiref.sync import sync_to_async
from django.contrib.auth.hashers import check_password,make_password
from rest_framework_simplejwt.views import TokenObtainPairView
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_framework.filters import SearchFilter as FS
from django.core.mail import send_mail,EmailMultiAlternatives
from django.template.loader import render_to_string
from django.conf import settings
from gestionUtilisateur.modules.admin_profil_user.models import admin_profil_user
from rest_framework.views import APIView 
from mixin import CustomPagination,DynamicExpandMixin
from rest_flex_fields.views import FlexFieldsModelViewSet

class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer

class AdminUserViewSet(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = admin_user.objects.all().order_by('nom')
    serializer_class_write= J_AdminUserSerializer2
    serializer_class_read= I_AdminUserSerializer2
    pagination_class=CustomPagination
    filter_backends = [FB,FS]
    filterset_fields = ['profil_id','log_in',"code_societe","fonction_id"]
    search_fields = ['telephone','nom','prenom']

    def perform_create(self, serializer):
        try:
            user = admin_user.objects.create_user(
                log_in=serializer.validated_data['log_in'],
                password=make_password(serializer.validated_data['password']),
                nom=serializer.validated_data['nom'],
                photo=serializer.validated_data.get('photo'),
                prenom=serializer.validated_data['prenom'],
                telephone=serializer.validated_data['telephone'],
                email_pro=serializer.validated_data['email_pro'],
                profil_id=serializer.validated_data['profil_id'],
                matricule=serializer.validated_data['matricule'],
                is_active=True)
            
            
            context = {
                    'nom': user.nom,
                    'prenom': user.prenom,
                    'nom_utilisateur': user.log_in,
                    'mot_de_passe': serializer.validated_data['password'],
                    'URL_de_connexion': 'https://apps.mediabox.bi:29781/auth/login/',
                }
            subject = 'creation du compte'
            from_email = settings.EMAIL_HOST_USER
            to_email = user.log_in

            html_message = render_to_string('send_mail.html', context)
            message = EmailMultiAlternatives(subject, html_message, from_email, [to_email])
            message.attach_alternative(html_message, "text/html")
            message.send(fail_silently=True)
            
            Response({"detail":"utilisateur cree avec succees","data":serializer.data})
            
        except Exception as e:
            Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    async def partial_update(self, request, *args, **kwargs):
        admin_id = request.data.get("admin_id")
        a_password = request.data.get("a_password")
        n_password = request.data.get("n_password")

        if admin_id and n_password:
            try:
                user = await admin_user.objects.aget(admin_id=admin_id)
                password_ok = await sync_to_async(check_password)(
                    a_password,
                    user.password
                )
                if not password_ok:
                    return Response(
                        {"detail": "Ancien mot de passe incorrect"},
                        status=status.HTTP_400_BAD_REQUEST
                    )

                # Mise à jour du mot de passe
                user.password = make_password(n_password)
                await sync_to_async(user.save)()

                return Response(
                    {"detail": "Mot de passe modifié avec succès"},
                    status=status.HTTP_200_OK
                )

            except admin_user.DoesNotExist:
                return Response(
                    {"detail": "Utilisateur non trouvé"},
                    status=status.HTTP_404_NOT_FOUND
                )

            except Exception as e:
                return Response(
                    {"detail": "Erreur lors du changement de mot de passe", "error": str(e)},
                    status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )

        user = await self.aget_object()

        serializer = I_AdminUserSerializer2(user, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)

        await sync_to_async(serializer.save)()

        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def paginate_queryset(self, queryset):
        if self.request.query_params.get('no_pagination', 'false').lower() == 'true':
            return None
        return super().paginate_queryset(queryset)
    
            
@api_view(['POST'])
def insert_admin_user(request):
    try:
        data = request.data.copy()

        # Vérification si le login ou l’email existe déjà
        if admin_user.objects.filter(log_in=data.get('log_in')).exists():
            return Response(
                {"error": "Ce nom d'utilisateur existe déjà."},
                status=status.HTTP_400_BAD_REQUEST
            )

        if admin_user.objects.filter(email_pro=data.get('email_pro')).exists():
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
            
            # try:
            #     context = {
            #         'nom': user.nom,
            #         'prenom': user.prenom,
            #         'nom_utilisateur': user.log_in,
            #         'URL_de_connexion': 'https://apps.mediabox.bi:29781/auth/login/',
            #     }
            #     subject = 'Création de votre compte administrateur'
            #     from_email = settings.EMAIL_HOST_USER
            #     to_email = user.email_pro

            #     html_message = render_to_string('send_mail.html', context)
            #     message = EmailMultiAlternatives(subject, html_message, from_email, [to_email])
            #     message.attach_alternative(html_message, "text/html")
            #     message.send(fail_silently=True)
            # except Exception as e:
            #     print(f"[EMAIL ERROR] {e}")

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
            user = admin_user.objects.get(admin_id=pk)
        except admin_user.DoesNotExist:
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
    


# from commande_app.autres_modules.email import send_email_auto 

# @api_view(['POST'])   
# def test_email_test(request):
#     try:
      
#         context={
#             'SUBJECT': 'Test Email',
#             'TEMPLATE': 'model_template.html',
#             'EMAIL': 'bimotiva1@gmail.com',
#             'ATTACHMENT': None
#         }

#         send_email_auto(context)
#     except Exception as e:
#         return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
#     return Response({"message": "Email sent successfully"}, status=status.HTTP_200_OK)
        
    
@api_view(['PATCH'])
def change_password_admin(request): 
    try:
        _A_PASS_WORD=request.data.get('A_PASSWORD')
        _N_PASS_WORD=request.data.get('N_PASSWORD')
        _ADMIN_ID=request.data.get("admin_id")
        
        user = admin_user.objects.get(admin_id=_ADMIN_ID)
    except admin_user.DoesNotExist:
        return Response({"errors": "Utilisateur non trouve"},status=status.HTTP_404_NOT_FOUND)

    if not check_password(_A_PASS_WORD,user.password):
        return Response({"detail":" Ancien mot de passe incorrect "},status=status.HTTP_400_BAD_REQUEST)
    new_hashed_password = make_password(_N_PASS_WORD)
    
    data={"password":new_hashed_password}
    serializer = I_AdminUserSerializer2(user, data=data ,partial=True)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response(serializer.data, status=status.HTTP_200_OK)