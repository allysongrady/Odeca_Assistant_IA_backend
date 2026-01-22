#!/usr/bin/env python
"""
Script pour créer le schéma starlink et la table starlink_type_client
"""
import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

# Configuration de la base de données depuis le .env
DB_NAME = os.getenv('POSTGRES_NAME', 'audit_odeca')
DB_USER = os.getenv('POSTGRES_USER', 'remote_user') 
DB_PASSWORD = os.getenv('POSTGRES_PASSWORD', 'remote_user')
DB_HOST = os.getenv('POSTGRES_HOST', 'prods.mediabox.bi')
DB_PORT = os.getenv('POSTGRES_PORT', '5432')

print(f'Tentative de connexion à: {DB_HOST}:{DB_PORT}/{DB_NAME} avec utilisateur {DB_USER}')

try:
    conn = psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        port=DB_PORT
    )
    
    cursor = conn.cursor()
    
    # Créer le schéma starlink
    cursor.execute('CREATE SCHEMA IF NOT EXISTS starlink;')
    print('✓ Schéma starlink créé')
    
    # Créer la table
    create_table_sql = """
        CREATE TABLE IF NOT EXISTS starlink.starlink_type_client (
            id integer NOT NULL GENERATED ALWAYS AS IDENTITY ( INCREMENT 1 START 1 MINVALUE 1 MAXVALUE 2147483647 CACHE 1 ),
            description character varying COLLATE pg_catalog."default",
            CONSTRAINT starlink_type_client_pkey PRIMARY KEY (id)
        );
    """
    cursor.execute(create_table_sql)
    print('✓ Table starlink_type_client créée')
    
    # Insérer quelques données de test
    insert_data_sql = """
        INSERT INTO starlink.starlink_type_client (description) VALUES 
        ('Client Particulier'),
        ('Client Entreprise'),
        ('Client Gouvernement'),
        ('Client ONG')
        ON CONFLICT DO NOTHING;
    """
    cursor.execute(insert_data_sql)
    print('✓ Données de test insérées')
    
    conn.commit()
    
    # Vérifier
    cursor.execute('SELECT COUNT(*) FROM starlink.starlink_type_client;')
    count = cursor.fetchone()[0]
    print(f'✓ Table créée avec {count} enregistrements')
    
    # Lister les données
    cursor.execute('SELECT id, description FROM starlink.starlink_type_client ORDER BY id;')
    rows = cursor.fetchall()
    print('\nDonnées dans la table:')
    for row in rows:
        print(f'  ID: {row[0]}, Description: {row[1]}')
    
    cursor.close()
    conn.close()
    print('\n✓ Connexion fermée')
    
except Exception as e:
    print(f'✗ Erreur: {e}')
    import traceback
    traceback.print_exc()