from django.db import models


class countries(models.Model):
    COUNTRY_ID =models.AutoField(primary_key=True,db_column='COUNTRY_ID')
    SortOrder = models.IntegerField(null=True)
    CommonName = models.CharField(max_length=38, null=True)
    FormalName = models.CharField(max_length=53, null=True)
    Type = models.CharField(max_length=23, null=True)
    Sub_Type = models.CharField(max_length=34, null=True)
    Sovereignty = models.CharField(max_length=14, null=True)
    Capital = models.CharField(max_length=78, null=True)
    ISO_4217_Currency_Code = models.CharField(max_length=11, null=True)
    ISO_4217_Currency_Name = models.CharField(max_length=14, null=True)
    ITU_T_Telephone_Code = models.CharField(max_length=16, null=True)
    ISO2LetterCode = models.CharField(max_length=2, null=True)
    ISO3Letter_Code = models.CharField(max_length=3, null=True)
    ISO_3166_1_Number= models.CharField(max_length=3, null=True)
    IANA_Country_Code_TLD = models.CharField(max_length=11, null=True)
   

    class Meta:
        db_table = 'countries'
    def __str__(self):
        return self.FormalName
    

