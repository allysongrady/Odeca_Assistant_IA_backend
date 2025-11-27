from .serialisers import *
from gestionUtilisateur.models import *
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework import viewsets
from django.contrib.auth.hashers import check_password,make_password
from rest_framework_simplejwt.views import TokenObtainPairView
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_framework.filters import SearchFilter as FS
from rest_framework.pagination import PageNumberPagination

from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from django.conf import settings
from gestionUtilisateur.modules.admin_profil_user.models import admin_profil_user
from rest_framework.views import APIView 
from django.shortcuts import get_list_or_404

class CustomPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'

class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer

class AdminUserViewSet(viewsets.ModelViewSet):
    queryset = admin_user.objects.all().order_by('NOM')
    serializer_class= AdminUserSerializer2
    pagination_class=CustomPagination
    filter_backends = [FB,FS]
    filterset_fields = ['PROFIL_ID','direction_id',"fonction_id",'LOG_IN']
    search_fields = ['TELEPHONE','NOM','PRENOM']
    
    def paginate_queryset(self, queryset):
        if self.request.query_params.get('no_pagination', 'false').lower() == 'true':
            return None
        return super().paginate_queryset(queryset)

    def perform_create(self, serializer):
        try:
            user = admin_user.objects.create_user(
                LOG_IN=serializer.validated_data['LOG_IN'],
                password=serializer.validated_data['password'],
                NOM=serializer.validated_data['NOM'],
                PHOTO=serializer.validated_data.get('PHOTO'),
                PRENOM=serializer.validated_data['PRENOM'],
                TELEPHONE=serializer.validated_data['TELEPHONE'],
                EMAIL_PRO=serializer.validated_data['EMAIL_PRO'],
                PROFIL_ID=serializer.validated_data['PROFIL_ID'],
                direction_id=serializer.validated_data['direction_id'],
                fonction_id=serializer.validated_data['fonction_id'],
                matricule=serializer.validated_data['matricule'],
                is_active=True,
            )

            serializer.instance = user
            
        except Exception as e:
            print(f"Erreur lors de la création de l'utilisateur: {e}")
            Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class get_secretireView(APIView):
    def get(self, request):
        profil_id = request.query_params.get("profil_id")

        if not profil_id:
            return Response({"detail": "Le paramètre 'profil_id' est obligatoire."},status=status.HTTP_400_BAD_REQUEST)

        queryset = admin_user_2.objects.select_related(
            "PROFIL_ID", "direction_id", "fonction_id"
        ).filter(
            PROFIL_ID=profil_id,
            fonction_id__in=[9,11]
        )
        qs=queryset.values('ADMIN_ID','NOM','PRENOM','LOG_IN','TELEPHONE','EMAIL_PRO','PHOTO','PROFIL_ID','direction_id','direction_id__direction_nom','fonction_id','fonction_id__description','matricule')
        return Response(qs, status=status.HTTP_200_OK)

class get_secretireView2(APIView):
    def get(self, request):
        profils = admin_profil_user.objects.values_list("PROFIL_ID", flat=True)

        if not profils:
            return Response({"message": "aucun profil trouver"}, status=404)

        qs = admin_user_2.objects.select_related(
            "PROFIL_ID", "direction_id", "fonction_id"
        ).filter(
            PROFIL_ID__in=profils,
            fonction_id__in=[9, 11,73]
        ).values(
            'ADMIN_ID', 'NOM', 'PRENOM',
            'PROFIL_ID', 'PROFIL_ID__PROFIL_DESCR','PROFIL_ID__DESCRIPTION',
            'fonction_id', 'fonction_id__description'
        ).order_by("PROFIL_ID__PROFIL_DESCR")

        return Response(list(qs), status=200)

    

@api_view(['POST'])
def insert_admin_user(request):
    try:
        data = request.data.copy()

        # Vérification si le login ou l’email existe déjà
        if admin_user.objects.filter(LOG_IN=data.get('LOG_IN')).exists():
            return Response(
                {"error": "Ce nom d'utilisateur existe déjà."},
                status=status.HTTP_400_BAD_REQUEST
            )

        if admin_user.objects.filter(EMAIL_PRO=data.get('EMAIL_PRO')).exists():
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

        serializer = admin_userSerializers(data=data)
        if serializer.is_valid():
            user = serializer.save(is_active=True)
            
            # try:
            #     context = {
            #         'NOM': user.NOM,
            #         'PRENOM': user.PRENOM,
            #         'nom_utilisateur': user.LOG_IN,
            #         'URL_de_connexion': 'https://apps.mediabox.bi:29781/auth/login/',
            #     }
            #     subject = 'Création de votre compte administrateur'
            #     from_email = settings.EMAIL_HOST_USER
            #     to_email = user.EMAIL_PRO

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
            user = admin_user.objects.get(ADMIN_ID=pk)
        except admin_user.DoesNotExist:
            return Response({'error': 'Utilisateur non trouvé.'}, status=status.HTTP_404_NOT_FOUND)

        if request.method in ['PUT', 'PATCH']:
            serializer = AdminUserSerializer2(user, data=request.data, partial=(request.method=='PATCH'))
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
        _ADMIN_ID=request.data.get("ADMIN_ID")
        
        user = admin_user.objects.get(ADMIN_ID=_ADMIN_ID)
    except admin_user.DoesNotExist:
        return Response({"errors": "Utilisateur non trouve"},status=status.HTTP_404_NOT_FOUND)

    if not check_password(_A_PASS_WORD,user.password):
        return Response({"detail":" Ancien mot de passe incorrect "},status=status.HTTP_400_BAD_REQUEST)
    new_hashed_password = make_password(_N_PASS_WORD)
    
    data={"password":new_hashed_password}
    serializer = admin_userSerializers(user, data=data ,partial=True)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response(serializer.data, status=status.HTTP_200_OK)
    
