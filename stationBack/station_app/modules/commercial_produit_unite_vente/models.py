from django.db import models
class commercial_produit_unite_vente(models.Model):
    description=models.CharField(max_length=255,null=True,db_column='description')

    class Meta:
        # managed:False
        db_table = 'commercial_produit_unite_vente'
    def __str__(self):
        return self.description 

