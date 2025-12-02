from django.db import models
class admin_profil_user(models.Model):
    profil_id=models.BigAutoField(primary_key=True) 
    profil_descr=models.CharField(max_length=100,null=True)
    code_societe=models.CharField(max_length=100,null=True)
    description=models.TextField(null=True)
    class Meta:
        # managed:False
        db_table = 'admin_profil_user'
    def __str__(self):
        return self.profil_descr 

