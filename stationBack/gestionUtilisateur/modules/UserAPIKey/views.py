from gestionUtilisateur.middleware.permissions import HasValidAPIKey
from rest_framework.permissions import AllowAny, IsAuthenticated
from gestionUtilisateur.middleware.permissions import HasValidAPIKey
from .serialisers import I_user_api_keySerializers
from rest_framework import viewsets
from .models import user_api_key
from rest_framework import viewsets, status
from rest_framework.response import Response
from django.utils import timezone
from datetime import timedelta
import secrets

class user_api_keyAPIView(viewsets.ModelViewSet):
    permission_classes = [AllowAny]
    queryset = user_api_key.objects.all().order_by('nom')
    serializer_class = I_user_api_keySerializers
    def create(self, request, *args, **kwargs):
        """
        Création ou mise à jour d'une clé API avec durée personnalisable :
        - nb_heure
        - nb_jour
        - nb_mois
        - nb_annee
        """
        nom = request.data.get('nom', 'mediabox')
        id_api = request.data.get("id_api", None)
        user_id = request.data.get('user_id', None)
        nb_heure = int(request.data.get('nb_heure', 0))
        nb_jour = int(request.data.get('nb_jour', 0))
        nb_mois = int(request.data.get('nb_mois', 0))
        nb_annee = int(request.data.get('nb_annee', 0))

        now = timezone.now()
        expires_at = now
        expires_at += timedelta(hours=nb_heure, days=nb_jour)
        expires_at += timedelta(days=nb_mois*30)
        expires_at += timedelta(days=nb_annee*365)

        key = secrets.token_urlsafe(128)

        _DATA = {
            'key': key,
            'nom': nom,
            'user': user_id,
            'expires_at': expires_at
        }

        # Création
        if request.method == 'POST':
            serializer = self.get_serializer(data=_DATA)
            serializer.is_valid(raise_exception=True)
            serializer.save()
            # TODO : envoyer l'email approprié ici
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        # Mise à jour
        elif request.method == 'PATCH':
            if not id_api:
                return Response({"detail": "ID de la clé API requis pour la mise à jour."}, status=status.HTTP_400_BAD_REQUEST)
            
            instance = user_api_key.objects.filter(id=id_api).first()
            if not instance:
                return Response({"detail": "Clé API non trouvée."}, status=status.HTTP_404_NOT_FOUND)

            serializer = self.get_serializer(instance, data=_DATA, partial=True)
            serializer.is_valid(raise_exception=True)
            serializer.save()
            # TODO : envoyer l'email approprié ici
            return Response(serializer.data, status=status.HTTP_200_OK)

        else:
            return Response({"detail": "Méthode non autorisée."}, status=status.HTTP_405_METHOD_NOT_ALLOWED)
