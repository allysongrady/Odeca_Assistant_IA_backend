from .models import commercial_produit_categorie
from rest_flex_fields import FlexFieldsModelSerializer
from rest_framework import serializers
from societe_app.modules.societe_societe.models import societe_societe
class I_commercial_produit_categorieSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=commercial_produit_categorie
        fields="__all__"
        
    
class Station_societeSerializer(FlexFieldsModelSerializer):
    # code_societe = serializers.SerializerMethodField()

    class Meta:
        model = commercial_produit_categorie
        fields = "__all__"

    # def get_code_societe(self, obj):
    #     code_societe = societe_societe.objects.filter(code_societe=obj.code_societe).first()
    #     if code_societe:
    #         return I_commercial_produit_categorieSerializers(code_societe).data
    #     return None