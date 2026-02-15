"""
    Author: Generated
    description: Permissions personnalisées pour les mesures d'indicateurs météo
    Date: 2026-02-15
"""
from rest_framework import permissions


class IsObserverOrReadOnly(permissions.BasePermission):
    """
    Permission personnalisée pour permettre uniquement aux observateurs
    de modifier leurs propres mesures
    """
    
    def has_object_permission(self, request, view, obj):
        # Les permissions de lecture sont autorisées pour tout le monde
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Les permissions d'écriture sont autorisées uniquement pour l'observateur
        return obj.observername == request.user.username


class CanValidateMeasure(permissions.BasePermission):
    """
    Permission pour valider les mesures (réservée aux autorités)
    """
    
    def has_permission(self, request, view):
        # Vérifier si l'utilisateur a le rôle d'autorité
        return request.user and request.user.is_staff


class IsAuthenticatedOrReadOnly(permissions.BasePermission):
    """
    Permission pour permettre la lecture à tous mais l'écriture uniquement aux authentifiés
    """
    
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user and request.user.is_authenticated
