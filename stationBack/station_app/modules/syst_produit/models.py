from django.db import models
class syst_produit(models.Model):
    description=models.CharField(max_length=255,null=True,db_column='description')

    class Meta:
        # managed:False
        db_table = 'syst_produit'
    def __str__(self):
        return self.description 

