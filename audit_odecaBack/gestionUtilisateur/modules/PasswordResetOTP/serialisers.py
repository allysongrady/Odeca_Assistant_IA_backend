# serializers.py
from rest_framework import serializers
from gestionUtilisateur.models import admin_user as User
from django.core.validators import validate_email
from django.core.exceptions import ValidationError as DjangoValidationError
import re

class ForgotPasswordRequestSerializer(serializers.Serializer):
    email = serializers.EmailField()
    
    def validate_email(self, value):
        try:
            validate_email(value)
        except DjangoValidationError:
            raise serializers.ValidationError("Adresse email invalide")

        if not User.objects.filter(log_in=value).exists():
            raise serializers.ValidationError("Aucun compte associé à cette adresse email")
        
        return value


class VerifyOTPSerializer(serializers.Serializer):
    email = serializers.EmailField()
    otp = serializers.CharField(max_length=6, min_length=6)
    
    def validate_otp(self, value):
        if not re.match(r'^\d{6}$', value):
            raise serializers.ValidationError("Le code OTP doit contenir exactement 6 chiffres")
        return value


class ResendOTPSerializer(serializers.Serializer):
    email = serializers.EmailField()
    
    def validate_email(self, value):
        if not User.objects.filter(log_in=value).exists():
            raise serializers.ValidationError("Aucun compte associé à cette adresse email")
        return value


class ResetPasswordSerializer(serializers.Serializer):
    email = serializers.EmailField()
    otp = serializers.CharField(max_length=6, min_length=6)
    reset_token = serializers.CharField(max_length=100)
    password = serializers.CharField(min_length=4)  # Minimum 4 caractères seulement
    
    def validate_password(self, value):
        # Validation minimale : au moins 4 caractères
        if len(value) < 4:
            raise serializers.ValidationError("Le mot de passe doit contenir au moins 4 caractères")
        
        return value