#!/usr/bin/env python
"""
Script pour corriger les tables de messagerie Starlink
"""

import os
import django
from django.db import connection

# Configuration Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'audit_odecaBack.settings')
django.setup()

def fix_messagerie_tables():
    """Ajoute les colonnes manquantes aux tables de messagerie"""
    
    sql_commands = [
        # Ajouter la colonne date_envoi si elle n'existe pas
        """
        ALTER TABLE starlink.starlink_messagerie_cibles 
        ADD COLUMN IF NOT EXISTS date_envoi timestamp with time zone;
        """,
        
        # Ajouter la colonne erreur si elle n'existe pas
        """
        ALTER TABLE starlink.starlink_messagerie_cibles 
        ADD COLUMN IF NOT EXISTS erreur text;
        """,
    ]
    
    with connection.cursor() as cursor:
        for i, sql in enumerate(sql_commands, 1):
            try:
                print(f"Exécution de la commande {i}/{len(sql_commands)}...")
                cursor.execute(sql)
                print(f"✓ Commande {i} exécutée avec succès")
            except Exception as e:
                print(f"✗ Erreur lors de l'exécution de la commande {i}: {e}")
    
    print("\n=== Vérification de la structure des tables ===")
    
    # Vérifier la structure de la table
    verification_query = """
    SELECT column_name, data_type, is_nullable 
    FROM information_schema.columns 
    WHERE table_schema = 'starlink' 
    AND table_name = 'starlink_messagerie_cibles'
    ORDER BY ordinal_position;
    """
    
    with connection.cursor() as cursor:
        cursor.execute(verification_query)
        columns = cursor.fetchall()
        
        print("Structure de la table starlink_messagerie_cibles:")
        for column in columns:
            print(f"  - {column[0]} ({column[1]}) - Nullable: {column[2]}")

if __name__ == "__main__":
    print("=== Correction des tables de messagerie Starlink ===")
    fix_messagerie_tables()
    print("=== Terminé ===")