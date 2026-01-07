# from gestionUtilisateur.modules.UserAPIKey.models import user_api_key as UserAPIKey
# from rest_framework.exceptions import PermissionDenied
# from rest_framework.permissions import BasePermission
# from django.utils import timezone
 
# class HasValidAPIKey(BasePermission):
#     def has_permission(self, request, view):
#         api_key = request.headers.get("X-API-KEY")
        
#         if not api_key:
#             raise PermissionDenied("Clé API manquante. Veuillez fournir une clé API valide .")
#         try:
#             key_obj = UserAPIKey.objects.only("expires_at","key").get(key=api_key)
#         except UserAPIKey.DoesNotExist:
#             raise PermissionDenied("Clé API invalide. La clé fournie n'existe pas.")

#         if key_obj.expires_at:
#             expires_at = key_obj.expires_at
#             now = timezone.now()
#             if timezone.is_naive(expires_at):
#                 expires_at = timezone.make_aware(expires_at)
#             if expires_at < now:
#                 raise PermissionDenied("Clé API expirée. Veuillez générer une nouvelle clé.")
#         request.user_api_key = key_obj
#         return True