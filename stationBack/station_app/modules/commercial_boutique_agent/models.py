from django.db import models
from gestionUtilisateur.models import admin_user
from station_app.modules.commercial_boutique.models import commercial_boutique

class commercial_boutique_agent(models.Model):
    id = models.BigAutoField(primary_key=True)
    id_boutique = models.ForeignKey(commercial_boutique, on_delete=models.CASCADE, null=True, db_column='id_boutique')
    id_user = models.ForeignKey(admin_user, on_delete=models.CASCADE, null=True, db_column='id_user')
    code_societe=models.CharField(max_length=100, null=True,db_column="code_societe")

    class Meta:
        db_table = "commercial_boutique_agent"
