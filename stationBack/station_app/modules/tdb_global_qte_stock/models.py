from django.db import models
class tdb_global_qte_stock(models.Model):
    # code_societe=models.CharField(max_length=255,null=True,db_column='code_societe')
    code_societe= models.CharField(primary_key=True,max_length=255, db_column='code_societe')
    qte_theorique=models.FloatField(null=True,db_column='qte_theorique')
    qte_reel=models.FloatField(null=True,db_column='qte_reel')

    class Meta:
        # managed:False
        db_table = 'tdb_global_qte_stock'
    def __str__(self):
        return str(self.code_societe)

