from django.db import models
class test_user(models.Model):
    id=models.AutoField(primary_key=True,db_column='id')
    nom=models.CharField(max_length=50,null=False,db_column='nom')
    
    class Meta:
        # managed=False
        db_table = 'test_user'
        
    def __str__(self):
        return str(self.nom)
    

    

