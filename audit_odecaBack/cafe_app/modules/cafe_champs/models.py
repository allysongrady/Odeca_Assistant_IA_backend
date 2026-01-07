from django.db import models
class cafe_champs(models.Model):
    CHAMP_ID=models.AutoField(primary_key=True,db_column='CHAMP_ID')
    CHAMP_DESCR=models.CharField(max_length=255,null=True,db_column='CHAMP_DESCR')
    SUPERFICIE=models.CharField(max_length=255,null=True,db_column='SUPERFICIE')
    COULEUR=models.CharField(max_length=255,null=True,db_column='COULEUR')
    CULTURE=models.CharField(max_length=255,null=True,db_column='CULTURE')
    POLYGONE=models.TextField(null=True,db_column='POLYGONE')
    TOKEN=models.TextField(null=True,db_column='TOKEN')
    ANALYSE=models.TextField(null=True,db_column='ANALYSE')
    CODE_CAFEICULTEUR=models.CharField(max_length=50,null=True,db_column='CODE_CAFEICULTEUR')
    NOM_CAFEICULTEUR=models.CharField(max_length=255,null=True,db_column='NOM_CAFEICULTEUR')
    NBRE_PLANTES=models.CharField(max_length=50,null=True,db_column='NBRE_PLANTES')
    class Meta:
        db_table = 'cafe_champs'
        
    def __str__(self):
        return str(self.CHAMP_DESCR)
    
    

