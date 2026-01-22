#!/usr/bin/env python
"""
Script pour tester la connexion Django et vérifier le search_path
"""
import os
import sys
import django

# Configuration Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'audit_odecaBack.settings')
sys.path.append('audit_odecaBack')
django.setup()

from django.db import connection

def test_django_connection():
    print("=== Test de connexion Django ===")
    
    try:
        with connection.cursor() as cursor:
            # Vérifier le search_path actuel
            cursor.execute("SHOW search_path;")
            search_path = cursor.fetchone()[0]
            print(f"✓ Search path actuel: {search_path}")
            
            # Vérifier si le schéma starlink existe
            cursor.execute("SELECT schema_name FROM information_schema.schemata WHERE schema_name = 'starlink';")
            schema_exists = cursor.fetchone()
            if schema_exists:
                print("✓ Schéma starlink existe")
            else:
                print("✗ Schéma starlink n'existe pas")
            
            # Vérifier si la table existe
            cursor.execute("""
                SELECT table_name 
                FROM information_schema.tables 
                WHERE table_schema = 'starlink' 
                AND table_name = 'starlink_type_client';
            """)
            table_exists = cursor.fetchone()
            if table_exists:
                print("✓ Table starlink.starlink_type_client existe")
                
                # Compter les enregistrements
                cursor.execute("SELECT COUNT(*) FROM starlink.starlink_type_client;")
                count = cursor.fetchone()[0]
                print(f"✓ Nombre d'enregistrements: {count}")
                
            else:
                print("✗ Table starlink.starlink_type_client n'existe pas")
            
            # Tester l'accès direct à la table
            try:
                cursor.execute("SELECT id, description FROM starlink.starlink_type_client LIMIT 3;")
                rows = cursor.fetchall()
                print("✓ Accès direct à la table réussi:")
                for row in rows:
                    print(f"  ID: {row[0]}, Description: {row[1]}")
            except Exception as e:
                print(f"✗ Erreur accès direct: {e}")
        
        print("\n=== Test terminé ===")
        
    except Exception as e:
        print(f"✗ Erreur lors du test: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_django_connection()