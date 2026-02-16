"""
Django models for the flood alert system - Simplified for Mediabox API
Automatic surveillance with AI analysis
"""
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class WeatherStation(models.Model):
    """Station météo Mediabox"""
    station_id = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=200, blank=True)
    description = models.CharField(max_length=200, blank=True)
    
    # Localisation
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    province_id = models.IntegerField(null=True, blank=True)
    commune_id = models.IntegerField(null=True, blank=True)
    zone_id = models.IntegerField(null=True, blank=True)
    colline_id = models.IntegerField(null=True, blank=True)
    
    # Contact
    contact_name = models.CharField(max_length=200, blank=True)
    contact_email = models.EmailField(blank=True)
    contact_tel = models.CharField(max_length=50, blank=True)
    
    # État
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['station_id']
    
    def __str__(self):
        return f"{self.station_id} - {self.name}"


class ZoneCharacteristics(models.Model):
    """Caractéristiques d'une zone pour l'analyse des risques"""
    zone_id = models.CharField(max_length=100, unique=True)
    name = models.CharField(max_length=200, blank=True)
    
    # Caractéristiques pour l'analyse
    pente_moyenne = models.FloatField(default=5.0, help_text="Pente moyenne en degrés")
    population = models.IntegerField(default=30000, help_text="Population de la zone")
    infrastructures_critiques = models.IntegerField(default=10, help_text="Nombre d'infrastructures critiques")
    incidents_historiques = models.IntegerField(default=3, help_text="Incidents passés")
    
    # Niveau de base de la rivière
    base_river_level = models.FloatField(default=1.5, help_text="Niveau base de la rivière en mètres")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['zone_id']
    
    def __str__(self):
        return f"{self.zone_id} - {self.name}"


class WeatherObservation(models.Model):
    """Observation météo depuis Mediabox"""
    station = models.ForeignKey(WeatherStation, on_delete=models.CASCADE, related_name='observations')
    
    # Temps
    obs_time_utc = models.DateTimeField()
    obs_time_local = models.DateTimeField()
    epoch = models.BigIntegerField()
    
    # Données météo
    temp_avg = models.FloatField(null=True, blank=True)  # Fahrenheit
    temp_high = models.FloatField(null=True, blank=True)
    temp_low = models.FloatField(null=True, blank=True)
    humidity_avg = models.IntegerField(null=True, blank=True)
    humidity_high = models.IntegerField(null=True, blank=True)
    humidity_low = models.IntegerField(null=True, blank=True)
    
    # Pluie (en pouces depuis la station)
    precip_rate = models.FloatField(default=0, help_text="Taux de précipitation")
    precip_total = models.FloatField(default=0, help_text="Total précipitation")
    
    # Vent
    windspeed_avg = models.FloatField(null=True, blank=True)
    windspeed_high = models.FloatField(null=True, blank=True)
    winddir_avg = models.IntegerField(null=True, blank=True)
    
    # Pression
    pressure_max = models.FloatField(null=True, blank=True)
    pressure_min = models.FloatField(null=True, blank=True)
    
    # Rayonnement solaire et UV
    solar_radiation_high = models.FloatField(null=True, blank=True)
    uv_high = models.IntegerField(null=True, blank=True)
    
    # Indicateur de traitement
    alert_processed = models.BooleanField(default=False)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-obs_time_utc']
        indexes = [
            models.Index(fields=['station', '-obs_time_utc']),
            models.Index(fields=['alert_processed']),
        ]
    
    def __str__(self):
        return f"{self.station.station_id} - {self.obs_time_local}"
    
    @property
    def precip_mm(self) -> float:
        """Précipitation en millimètres"""
        return self.precip_total * 25.4
    
    @property
    def temp_celsius(self) -> float:
        """Température en Celsius"""
        return (self.temp_avg - 32) * 5 / 9 if self.temp_avg else None


class RiskAssessment(models.Model):
    """Évaluation des risques générée par l'IA"""
    RISK_LEVELS = [
        ('FAIBLE', 'Faible'),
        ('MODERE', 'Modéré'),
        ('ELEVE', 'Élevé'),
        ('CRITIQUE', 'Critique'),
    ]
    
    # Référence vers la zone et observation
    zone_id = models.CharField(max_length=100, db_index=True)
    zone_name = models.CharField(max_length=200, blank=True)
    observation = models.ForeignKey(WeatherObservation, on_delete=models.SET_NULL, null=True, blank=True)
    
    # Données utilisées pour l'analyse
    pluie_mm_24h = models.FloatField()
    niveau_riviere_m = models.FloatField()
    
    # Résultat de l'IA
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    score = models.FloatField(
        validators=[MinValueValidator(0), MaxValueValidator(1)],
        help_text="Risk score from 0 to 1"
    )
    level = models.CharField(max_length=20, choices=RISK_LEVELS, db_index=True)
    explanation = models.TextField(help_text="AI-generated explanation")
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['zone_id', '-created_at']),
            models.Index(fields=['level']),
        ]
    
    def __str__(self):
        return f"{self.zone_id} - {self.level} ({self.score:.2f})"


class AlertDecision(models.Model):
    """Décision d'alerte générée par l'IA"""
    ALERT_LEVELS = [
        ('VERT', 'Vert - Information'),
        ('JAUNE', 'Jaune - Attention'),
        ('ORANGE', 'Orange - Alerte'),
        ('ROUGE', 'Rouge - Urgence'),
    ]
    
    assessment = models.OneToOneField(
        RiskAssessment, 
        on_delete=models.CASCADE, 
        related_name='decision'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    
    alert_level = models.CharField(max_length=20, choices=ALERT_LEVELS)
    should_alert = models.BooleanField(default=False)
    message_fr = models.TextField(help_text="Alert message in French")
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['should_alert', '-created_at']),
        ]
    
    def __str__(self):
        return f"{self.assessment.zone_id} - {self.alert_level}"


class AlertDiffusion(models.Model):
    """Enregistrement des diffusions d'alertes"""
    CHANNELS = [
        ('SMS', 'SMS'),
        ('WHATSAPP', 'WhatsApp'),
        ('RADIO', 'Radio'),
        ('WEB', 'Site Web'),
        ('MOBILE_APP', 'Application Mobile'),
    ]
    
    decision = models.ForeignKey(AlertDecision, on_delete=models.CASCADE, related_name='diffusions')
    channel = models.CharField(max_length=20, choices=CHANNELS)
    sent = models.BooleanField(default=False)
    sent_at = models.DateTimeField(null=True, blank=True)
    error_message = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['channel', 'sent']),
        ]
    
    def __str__(self):
        status = "OK" if self.sent else "PENDING"
        return f"{self.decision.assessment.zone_id} - {self.channel} {status}"


class FeedbackEvent(models.Model):
    """Retour sur les alertes diffusées"""
    decision = models.ForeignKey(AlertDecision, on_delete=models.CASCADE, related_name='feedback')
    zone_id = models.CharField(max_length=100, db_index=True)
    channel = models.CharField(max_length=20)
    success = models.BooleanField(default=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['zone_id', '-created_at']),
            models.Index(fields=['success']),
        ]
    
    def __str__(self):
        status = "OK" if self.success else "FAIL"
        return f"{self.zone_id} - {self.channel} {status}"


class SurveillanceStatus(models.Model):
    """Statut de la surveillance automatique"""
    is_running = models.BooleanField(default=False)
    last_check = models.DateTimeField(null=True, blank=True)
    last_success = models.DateTimeField(null=True, blank=True)
    last_error = models.TextField(blank=True)
    total_checks = models.IntegerField(default=0)
    total_alerts = models.IntegerField(default=0)
    interval_seconds = models.IntegerField(default=300)  # 5 minutes par défaut
    
    class Meta:
        verbose_name = "Statut de surveillance"
        verbose_name_plural = "Statuts de surveillance"
    
    @classmethod
    def get_status(cls):
        """Récupère ou crée le statut unique"""
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj
    
    def __str__(self):
        return f"Running: {self.is_running}, Last check: {self.last_check}"


class AlertRecipient(models.Model):
    """Destinataire des alertes"""
    CHANNEL_CHOICES = [
        ('SMS', 'SMS'),
        ('WHATSAPP', 'WhatsApp'),
        ('MOBILE_APP', 'Application Mobile'),
        ('ALL', 'Tous les canaux'),
    ]
    
    name = models.CharField(max_length=200)
    phone = models.CharField(max_length=20, blank=True, help_text="Format: +25771234567")
    email = models.EmailField(blank=True)
    device_token = models.CharField(max_length=255, blank=True, help_text="FCM token for push notifications")
    
    # Zones d'intérêt
    zones = models.ManyToManyField(ZoneCharacteristics, blank=True, related_name='recipients')
    
    # Canaux préférés
    preferred_channels = models.JSONField(default=list, help_text="List of preferred channels")
    
    # Statut
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['name']
        verbose_name = "Destinataire d'alerte"
        verbose_name_plural = "Destinataires d'alerte"
    
    def __str__(self):
        return f"{self.name} ({self.phone})"


class SystemLog(models.Model):
    """Logs système pour le suivi des opérations"""
    LOG_LEVELS = [
        ('DEBUG', 'Debug'),
        ('INFO', 'Info'),
        ('WARNING', 'Warning'),
        ('ERROR', 'Error'),
        ('CRITICAL', 'Critical'),
    ]
    
    LOG_MODULES = [
        ('SURVEILLANCE', 'Surveillance'),
        ('ANALYSIS', 'Analyse IA'),
        ('SENDING', 'Envoi alertes'),
        ('API', 'API'),
        ('DATABASE', 'Base de données'),
        ('SYSTEM', 'Système'),
    ]
    
    timestamp = models.DateTimeField(auto_now_add=True, db_index=True)
    level = models.CharField(max_length=20, choices=LOG_LEVELS, default='INFO')
    module = models.CharField(max_length=30, choices=LOG_MODULES, default='SYSTEM')
    message = models.TextField()
    details = models.JSONField(default=dict, blank=True)
    zone_id = models.CharField(max_length=100, blank=True, db_index=True)
    
    class Meta:
        ordering = ['-timestamp']
        indexes = [
            models.Index(fields=['level', '-timestamp']),
            models.Index(fields=['module', '-timestamp']),
        ]
        verbose_name = "Log système"
        verbose_name_plural = "Logs système"
    
    def __str__(self):
        return f"[{self.level}] {self.module}: {self.message[:50]}"
    
    @classmethod
    def log(cls, level: str, module: str, message: str, zone_id: str = '', details: dict = None):
        """Create a log entry"""
        return cls.objects.create(
            level=level,
            module=module,
            message=message,
            zone_id=zone_id,
            details=details or {}
        )
    
    @classmethod
    def info(cls, module: str, message: str, **kwargs):
        return cls.log('INFO', module, message, **kwargs)
    
    @classmethod
    def warning(cls, module: str, message: str, **kwargs):
        return cls.log('WARNING', module, message, **kwargs)
    
    @classmethod
    def error(cls, module: str, message: str, **kwargs):
        return cls.log('ERROR', module, message, **kwargs)
    
    @classmethod
    def critical(cls, module: str, message: str, **kwargs):
        return cls.log('CRITICAL', module, message, **kwargs)
