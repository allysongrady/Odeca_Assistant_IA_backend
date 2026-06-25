from django.db import models
from ..type_bailleur.models import type_bailleur

class bailleur(models.Model):
    id = models.AutoField(primary_key=True)
    code = models.CharField(max_length=200,null=True, blank=True, db_column="code")
    name = models.CharField(max_length=200,null=True, blank=True, db_column="name")
    type_bailleur_id = models.ForeignKey(type_bailleur,on_delete=models.SET_NULL,null=True,blank=True,db_column="type_bailleur_id")
    telephone = models.CharField(max_length=50,null=True, blank=True, db_column="telephone")
    email = models.CharField(max_length=100,null=True, blank=True, db_column="email")
    created_at = models.DateTimeField(auto_now_add=True, blank=True, null=True,db_column="created_at")
    updated_at = models.DateTimeField(auto_now_add=True, blank=True, null=True,db_column="updated_at")

    class Meta:
        db_table = "bailleur"
