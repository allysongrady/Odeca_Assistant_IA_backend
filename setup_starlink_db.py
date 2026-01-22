#!/usr/bin/env python
"""
Script pour créer le schéma starlink et la table starlink_type_client
"""
import os
import sys
import django
import psycopg2
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

# Configuration de la base de données
DB_NAME = os.getenv("POSTGRES_NAME", "audit_odeca")
DB_USER = os.getenv("POSTGRES_USER", "postgres")
DB_PASSWORD = os.getenv("POSTGRES_PASSWORD", "12345")
DB_HOST = os.getenv("POSTGRES_HOST", "localhost")
DB_PORT = os.getenv("POSTGRES_PORT", "5432")

def create_starlink_schema():
    """Créer le schéma starlink et la table"""
    try:
        # Connexion à la base de données
        conn = psycopg2.connect(
            host=DB_HOST,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD,
            port=DB_PORT
        )
        
        cursor = conn.cursor()
        
        # Lire le fichier SQL
        with open('create_starlink_schema.sql', 'r', encoding='utf-8') as file:
            sql_commands = file.read()
        
        # Exécuter les commandes SQL
        cursor.execute(sql_commands)
        conn.commit()
        
        print("✓ Schéma starlink et table starlink_type_client créés avec succès!")
        
        # Vérifier que la table existe
        cursor.execute("SELECT COUNT(*) FROM starlink.starlink_type_client;")
        count = cursor.fetchone()[0]
        print(f"✓ Table créée avec {count} enregistrements de test")
        
        cursor.close()
        conn.close()
        
    except Exception as e:
        print(f"✗ Erreur lors de la création: {e}")

if __name__ == "__main__":
    create_starlink_schema()