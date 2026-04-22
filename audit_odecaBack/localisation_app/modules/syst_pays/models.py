from django.db import models
class syst_pays(models.Model):
    id=models.BigAutoField(primary_key=True) 
    nom=models.CharField(max_length=100,null=True)
    capitale=models.CharField(max_length=100,null=True)
    code=models.CharField(max_length=100,null=True)
    
    class Meta:
        db_table = 'syst_pays'
        
    def __str__(self):
        return self.nom
    
class syst_pays_old(models.Model):
    id=models.BigAutoField(primary_key=True) 
    nom=models.CharField(max_length=100,null=True)
    capitale=models.CharField(max_length=100,null=True)
    code=models.CharField(max_length=100,null=True)
    
    class Meta:
        db_table = 'syst_pays_old'
        
    def __str__(self):
        return self.nom