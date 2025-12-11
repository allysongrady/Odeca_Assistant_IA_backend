from django.db import models
class commercial_produit_categorie(models.Model):
    code_societe=models.CharField(max_length=100,null=True,db_column='code_societe')
    description=models.CharField(max_length=255,null=True,db_column='description')
   
    class Meta:
        # managed:False
        db_table = 'commercial_produit_categorie'
    def __str__(self):
        return self.description 

