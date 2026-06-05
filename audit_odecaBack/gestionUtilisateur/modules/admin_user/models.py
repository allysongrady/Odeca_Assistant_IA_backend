from django.db import models
from gestionUtilisateur.modules.module.models import module
from gestionUtilisateur.modules.module_route.models import module_route
from gestionUtilisateur.modules.admin_profil_user.models import admin_profil_user
from localisation_app.modules.syst_fonction.models import SystFonction

from starlink_app.modules.starlink_client.models import StarlinkClient

class admin_user_new(models.Model):
    admin_id = models.BigAutoField(primary_key=True, db_column='admin_id')
    nom = models.TextField(null=False, db_column='nom')
    log_in = models.EmailField(max_length=255, unique=True, null=False, db_column='log_in')
    password = models.CharField(max_length=128, null=False, db_column='password')
    prenom = models.CharField(max_length=255, null=True, db_column='prenom')
    telephone = models.CharField(max_length=25, null=True, db_column='telephone')
    email_pro = models.CharField(max_length=255, null=True, db_column='email_pro')
    photo=models.ImageField(upload_to='admin_user/PHOTOS', null=True, db_column='photo', max_length=300)
    profil_id = models.ForeignKey(admin_profil_user, null=True, on_delete=models.CASCADE, db_column='profil_id',related_name="admin_user_fonction")
    fonction_id = models.ForeignKey(
    SystFonction,
    null=True,
    on_delete=models.CASCADE,
    db_column='fonction_id',
    related_name='user_fonction_new'
)

    is_active = models.BooleanField(default=True, db_column='is_actif')
    code_societe=models.CharField(max_length=100,null=True)
    is_superuser = models.BooleanField(default=False, db_column='is_superuser')
    date_create = models.DateTimeField(auto_now_add=True, db_column='date_create')
    color = models.CharField(max_length=50, null=True, db_column='color')
    piece_justificatif = models.FileField(null=True, db_column='piece_justificatif')
    client_id = models.ForeignKey(StarlinkClient, null=True, on_delete=models.SET_NULL, db_column='client_id', related_name='admin_users_new')

    class Meta:
        db_table = 'admin_user'
        managed = False

    def __str__(self):
        return f"{self.nom}"
