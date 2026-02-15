
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'audit_odecaBack.settings')
django.setup()

from django.db import connection

def inspect_table(table_name):
    with connection.cursor() as cursor:
        try:
            # Pour PostgreSQL (vu psycopg dans la traceback)
            cursor.execute(f"""
                SELECT column_name, data_type 
                FROM information_schema.columns 
                WHERE table_name = '{table_name}'
            """)
            columns = cursor.fetchall()
            print(f"Table: {table_name}")
            for col in columns:
                print(f"  - {col[0]} ({col[1]})")
        except Exception as e:
            print(f"Error inspecting {table_name}: {e}")

if __name__ == "__main__":
    inspect_table('syst_provinces')
    inspect_table('ews_rule')
