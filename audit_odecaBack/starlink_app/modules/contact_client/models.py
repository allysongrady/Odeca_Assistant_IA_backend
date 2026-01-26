# models.py
from django.db import models

class ContactClient(models.Model):
    ID_CONTACT_CLIENT = models.AutoField(primary_key=True, db_column='ID_CONTACT_CLIENT')
    DATE_RECEPTION = models.DateTimeField(null=True, blank=True, db_column='DATE_RECEPTION')
    NOM_CLIENT = models.CharField(max_length=100, null=True, blank=True, db_column='NOM_CLIENT')
    NOTRE_CLIENT = models.BooleanField(null=True, blank=True, db_column='NOTRE_CLIENT')
    CODE_CLIENT = models.CharField(max_length=50, null=True, blank=True, db_column='CODE_CLIENT')
    TYPE_CLIENT = models.IntegerField(null=True, blank=True, db_column='TYPE_CLIENT')
    CANAL_RECEPTION = models.BooleanField(null=True, blank=True, db_column='CANAL_RECEPTION')
    SUJET_DEMANDE = models.TextField(null=True, blank=True, db_column='SUJET_DEMANDE')
    DESCRIPTION_DEMANDE = models.TextField(null=True, blank=True, db_column='DESCRIPTION_DEMANDE')
    NOM_CONTACT = models.CharField(max_length=100, null=True, blank=True, db_column='NOM_CONTACT')
    PRENOM_CONTACT = models.CharField(max_length=100, null=True, blank=True, db_column='PRENOM_CONTACT')
    ACTION = models.TextField(null=True, blank=True, db_column='ACTION')
    COMMENTAIRE = models.TextField(null=True, blank=True, db_column='COMMENTAIRE')
    CODE_DECLARANT = models.CharField(max_length=50, null=True, blank=True, db_column='CODE_DECLARANT')
    DATE_INSERTION = models.DateTimeField(auto_now_add=True, db_column='DATE_INSERTION')
    ID_ASTATUT_CONTACT = models.SmallIntegerField(null=True, blank=True, db_column='ID_ASTATUT_CONTACT')
    ID_JSON = models.IntegerField(null=True, blank=True, db_column='ID_JSON')
    PATH_PROFORMA = models.ImageField(upload_to="proforma/", max_length=255, null=True, blank=True, db_column='PATH_PROFORMA')


    class Meta:
        db_table = 'contact_client'
    
    def __str__(self):
        return f"{self.NOM_CLIENT}"