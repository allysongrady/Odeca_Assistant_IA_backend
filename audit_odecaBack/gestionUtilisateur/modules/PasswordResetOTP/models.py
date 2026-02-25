# models.py
from django.db import models
from gestionUtilisateur.models import admin_user as User
from django.utils import timezone
from datetime import timedelta
import secrets

class PasswordResetOTP(models.Model):
    id=models.BigAutoField(primary_key=True, db_column="id")
    user_id = models.ForeignKey(User, on_delete=models.CASCADE,db_column="user_id")
    email = models.EmailField(db_column="email")
    otp = models.CharField(max_length=6,db_column="otp")
    reset_token = models.CharField(max_length=100, unique=True,db_column="reset_token")
    is_verified = models.BooleanField(default=False,db_column="is_verified")
    is_used = models.BooleanField(default=False,db_column="is_used")
    created_at = models.DateTimeField(auto_now_add=True,db_column="created_at")
    verified_at = models.DateTimeField(null=True, blank=True,db_column="verified_at")
    expires_at = models.DateTimeField(db_column="expires_at", null=True, blank=True)
    
    class Meta:
        ordering = ['-created_at']
        db_table = 'password_reset_otp'
    
    def save(self, *args, **kwargs):
        if not self.reset_token:
            self.reset_token = secrets.token_urlsafe(32)
        if not self.expires_at:
            # Utiliser le fuseau horaire local configuré dans settings
            from django.conf import settings
            import pytz
            
            # Obtenir le fuseau horaire local
            local_tz = pytz.timezone(settings.TIME_ZONE)  # Africa/Bujumbura
            
            # Créer l'heure actuelle dans le fuseau local
            local_now = timezone.now().astimezone(local_tz)
            
            # Ajouter 30 minutes
            local_expires = local_now + timedelta(minutes=30)
            
            # Stocker en UTC dans la base
            self.expires_at = local_expires
            
        super().save(*args, **kwargs)
    
    def is_expired(self):
        # Comparer dans le fuseau horaire local
        from django.conf import settings
        from django.utils.timezone import now, make_aware, is_aware
        import pytz
        
        if not self.expires_at:
            return True
        
        # Obtenir le fuseau horaire local
        local_tz = pytz.timezone(settings.TIME_ZONE)  # Africa/Bujumbura
        
        # Obtenir l'heure actuelle dans le fuseau local
        current = now().astimezone(local_tz)
        
        # S'assurer que expires_at est timezone-aware
        expires = self.expires_at
        if not is_aware(expires):
            expires = make_aware(expires, local_tz)
        else:
            expires = expires.astimezone(local_tz)
        
        return current > expires
    
    def __str__(self):
        return f"OTP for {self.email} - {self.otp}"