import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'audit_odecaBack.settings')
django.setup()

from starlink_assistant.tools.services.train_tools import training_tools

if __name__ == "__main__":
    training_tools()
