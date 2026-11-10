#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys
from django.db.migrations.loader import MigrationLoader

_original_load_disk = MigrationLoader.load_disk
def _patched_load_disk(self):
    _original_load_disk(self)
    
    if ('gestionUtilisateur', '0001_initial') in self.disk_migrations:
        mig = self.disk_migrations[('gestionUtilisateur', '0001_initial')]
        mig.dependencies = [d for d in mig.dependencies if d != ('starlink_app', '0021_initial')]

MigrationLoader.load_disk = _patched_load_disk

def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'audit_odecaBack.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
