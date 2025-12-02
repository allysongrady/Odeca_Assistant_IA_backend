from django.db import models
from gestionUtilisateur.modules.admin_profil_user.models import admin_profil_user
# from localisation_app.modules.syst_direction.models import SystDirection
# from localisation_app.modules.syst_fonction.models import SystFonction
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager, Group, Permission
  
class AdminUserManager(BaseUserManager):
    def create_user(self, LOG_IN,password=None, **extra_fields):
        if not LOG_IN:
            raise ValueError('Email doit être défini')
        LOG_IN = self.normalize_email(LOG_IN)
        user = self.model(LOG_IN=LOG_IN, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

#
class admin_user(AbstractBaseUser, PermissionsMixin):
    ADMIN_ID = models.BigAutoField(primary_key=True, db_column='ADMIN_ID')
    NOM = models.TextField(null=False, db_column='NOM')
    LOG_IN = models.EmailField(max_length=255, unique=True, null=False, db_column='LOG_IN')
    PRENOM = models.CharField(max_length=255, null=True, db_column='PRENOM')
    TELEPHONE = models.CharField(max_length=25, null=True, db_column='TELEPHONE')
    EMAIL_PRO = models.CharField(max_length=255, null=True, db_column='EMAIL_PRO')
    PHOTO=models.ImageField(upload_to='admin_user/PHOTOS', null=True, db_column='PHOTO', max_length=300)
    PROFIL_ID = models.ForeignKey(admin_profil_user, null=True, on_delete=models.CASCADE, db_column='PROFIL_ID',related_name="admin_user")
    # direction_id = models.ForeignKey(SystDirection, null=True, on_delete=models.CASCADE, db_column='direction_id',related_name="syst_direction_user")
    # fonction_id=models.ForeignKey(SystFonction, null=True, on_delete=models.CASCADE, db_column='fonction_id', related_name="syst_fonction_user")
    id_qualification=models.IntegerField(null=True, db_column='id_qualification')
    matricule = models.CharField(max_length=100, null=True, db_column='matricule')
    is_active = models.BooleanField(default=True, db_column='IS_ACTIF')
    is_requerant=models.SmallIntegerField(null=True,default=0, db_column='is_requerant')
    is_staff = None
    date_joined = models.DateTimeField(auto_now_add=True, db_column='DATE_CREATE')
    groups = models.ManyToManyField(
        Group,
        related_name="admin_user_groups",  # <-- changer le related_name
        blank=True,
        help_text="The groups this user belongs to.",
        verbose_name="groups",
    )
    user_permissions = models.ManyToManyField(
        Permission,
        related_name="admin_user_permissions",
        blank=True,
        help_text="Specific permissions for this user.",
        verbose_name="user permissions",
    )
    
    USERNAME_FIELD = 'LOG_IN'
    
    objects = AdminUserManager()

    class Meta:
        db_table = 'admin_user'

    def __str__(self):
        return self.NOM

class admin_user_2(models.Model):
    ADMIN_ID = models.BigAutoField(primary_key=True, db_column='ADMIN_ID')
    NOM = models.CharField(max_length=50, null=False, db_column='NOM')
    LOG_IN = models.EmailField(max_length=50, unique=True, null=False, db_column='LOG_IN')
    PRENOM = models.CharField(max_length=50, null=True, db_column='PRENOM')
    TELEPHONE = models.CharField(max_length=25, null=True, db_column='TELEPHONE')
    EMAIL_PRO = models.CharField(max_length=50, null=True, db_column='EMAIL_PRO')
    PHOTO=models.ImageField(upload_to='admin_user/PHOTOS', null=True, db_column='PHOTO', max_length=300)
    PROFIL_ID = models.ForeignKey(admin_profil_user, null=True, on_delete=models.CASCADE, db_column='profil_id',related_name="admin_user1")
    # direction_id = models.ForeignKey(SystDirection, null=True, on_delete=models.CASCADE, db_column='direction_id',related_name="syst_direction_user1")
    # fonction_id=models.ForeignKey(SystFonction, null=True, on_delete=models.CASCADE, db_column='fonction_id', related_name="syst_fonction_user1")
    id_qualification=models.IntegerField(null=True, db_column='id_qualification')
    is_requerant=models.SmallIntegerField(null=True,default=0, db_column='is_requerant')
    matricule = models.CharField(max_length=100, null=True, db_column='matricule')
    is_active = models.BooleanField(default=True, db_column='IS_ACTIF')
    is_staff = None
     
    class Meta:
        managed=False
        db_table = 'admin_user' 

    def __str__(self):
        return self.NOM