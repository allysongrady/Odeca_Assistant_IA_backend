from django.db import models
class commercial_commande_acha_type_depense(models.Model):
    description=models.CharField(max_length=255,null=True,db_column='description')

    class Meta:
        # managed:False
        db_table = 'commercial_commande_acha_type_depense'
    def __str__(self):
        return self.description 

