from rest_framework import serializers
from .models import vision_institution
from gestionUtilisateur.modules.admin_user.serialisers import *
from rest_flex_fields import FlexFieldsModelSerializer


# class I_vision_institutionSerializers(serializers.ModelSerializer):
#     class Meta:
#         model=vision_institution
#         fields="__all__"

class vision_institutionSerializers(serializers.ModelSerializer):
    # representant = serializers.SerializerMethodField()

    class Meta:
        model=vision_institution
        fields="__all__"

    
    # def get_representant(self, obj):
    #     from gestionUtilisateur.modules.admin_user.models import admin_user_new
    #     if not obj.code:
    #         return None
            
    #     user = admin_user_new.objects.filter(code_societe=obj.code).first()
    #     if user:
    #         return {
    #             "nom": user.nom,
    #             "prenom": user.prenom,
    #             "email": user.log_in,
    #             "telephone": user.telephone,
    #             "email_pro": user.email_pro,
    #             "id": user.admin_id
    #         }
    #     return None
    
class I_vision_institutionSerializers(FlexFieldsModelSerializer):
    admin_id = serializers.SerializerMethodField()

    class Meta:
        model=vision_institution #
        fields="__all__"
        expandable_fields = {
          'admin_id': I_AdminUserSerializer2,
          
          
          }