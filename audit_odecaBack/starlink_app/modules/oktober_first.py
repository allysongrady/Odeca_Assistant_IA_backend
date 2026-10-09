from django.db import models

class ImageUpload(models.Model):
    id = models.AutoField(primary_key=True, db_column='id')
    image = models.ImageField(upload_to='oktoberFirst/', db_column='image')  # Les images seront stockées dans MEDIA_ROOT/images/
    created_at = models.DateTimeField(auto_now_add=True, db_column='created_at')

    class Meta:
            db_table = 'oktober_fest_images'  # Nom de la table dans la base de données

    def __str__(self):
        return f"Image {self.id} - {self.created_at}"
    

from rest_framework import serializers

class ImageUploadSerializer(serializers.ModelSerializer):
    class Meta:
        model = ImageUpload
        fields = ['id', 'image', 'created_at']
        



from rest_framework.views import APIView
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.pagination import PageNumberPagination

# Endpoint 1 : Enregistrement de plusieurs images
class UploadImagesView(APIView):
    parser_classes = (MultiPartParser, FormParser)

    def post(self, request, *args, **kwargs):
        # 'images' doit correspondre à la clé envoyée par le FormData du frontend
        images = request.FILES.getlist('images')

        if not images:
            return Response(
                {"error": "Aucune image n'a été fournie."}, 
                status=status.HTTP_400_BAD_REQUEST
            )

        created_images = []
        for img in images:
            obj = ImageUpload.objects.create(image=img)
            created_images.append(obj)

        serializer = ImageUploadSerializer(created_images, many=True, context={'request': request})
        return Response(serializer.data, status=status.HTTP_201_CREATED)


# Configuration de la pagination
class StandardResultsSetPagination(PageNumberPagination):
    page_size = 10  # Nombre d'éléments par page
    page_size_query_param = 'page_size'
    max_page_size = 100


# Endpoint 2 : Récupération des images avec pagination
class ListImagesView(generics.ListAPIView):
    queryset = ImageUpload.objects.all().order_by('-created_at')
    serializer_class = ImageUploadSerializer
    pagination_class = StandardResultsSetPagination        