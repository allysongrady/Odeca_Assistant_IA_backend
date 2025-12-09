from django.db import models
class tdb_global_nb_c_s_p(models.Model):
    # code_societe=models.CharField(max_length=255,null=True,db_column='code_societe')
    code_societe= models.CharField(primary_key=True,max_length=255, db_column='code_societe')
    nb_citerne=models.FloatField(null=True,db_column='nb_citerne')
    nb_station=models.FloatField(null=True,db_column='nb_station')
    nb_pompe=models.FloatField(null=True,db_column='nb_pompe')

    class Meta:
        # managed:False
        db_table = 'tdb_global_nb_c_s_p'
    def __str__(self):
        return str(self.code_societe)

