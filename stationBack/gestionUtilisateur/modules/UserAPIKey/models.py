from django.db import models
from django.utils import timezone
from gestionUtilisateur.models import admin_user

class user_api_key(models.Model):
    user = models.OneToOneField(admin_user, null=True, on_delete=models.CASCADE)
    key = models.CharField(max_length=255, unique=True)
    nom = models.CharField(max_length=255, null=False)
    expires_at = models.DateTimeField(null=True, blank=True) 
    create_at = models.DateTimeField(auto_now_add=True,db_column="create_at")

    def is_valid(self):
        return self.expires_at is None or self.expires_at > timezone.now()
    
    class Meta:
        db_table = 'user_api_key'
        
    def __str__(self):
        return self.nom