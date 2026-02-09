"""
Patch pour désactiver la vérification de version PostgreSQL
"""
from django.db.backends.base import base

# Sauvegarder la méthode originale
_original_check = base.BaseDatabaseWrapper.check_database_version_supported

def patched_check(self):
    """Version patchée qui ignore la vérification de version PostgreSQL"""
    # Ne rien faire - accepter toutes les versions
    pass

# Appliquer le patch
base.BaseDatabaseWrapper.check_database_version_supported = patched_check
