#!/usr/bin/env python
"""
Script pour créer la table starlink_client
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

print(f'Création de la table starlink_client...')

try:
    conn = psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        port=DB_PORT
    )
    
    cursor = conn.cursor()
    
    # Créer la table starlink_client
    create_table_sql = """
        CREATE TABLE IF NOT EXISTS starlink.starlink_client (
            id integer NOT NULL GENERATED ALWAYS AS IDENTITY ( INCREMENT 1 START 1 MINVALUE 1 MAXVALUE 2147483647 CACHE 1 ),
            nom character varying COLLATE pg_catalog."default",
            type_client integer,
            telephone character varying COLLATE pg_catalog."default",
            email character varying COLLATE pg_catalog."default",
            CONSTRAINT starlink_client_pkey PRIMARY KEY (id)
        );
    """
    cursor.execute(create_table_sql)
    print('✓ Table starlink_client créée')
    
    # Insérer quelques données de test
    insert_data_sql = """
        INSERT INTO starlink.starlink_client (nom, type_client, telephone, email) VALUES 
        ('Jean Dupont', 1, '+257 79 123 456', 'jean.dupont@email.com'),
        ('Société ABC', 2, '+257 22 345 678', 'contact@abc.bi'),
        ('Ministère XYZ', 3, '+257 22 987 654', 'info@ministere.gov.bi'),
        ('ONG Développement', 4, '+257 79 555 123', 'contact@ong-dev.org')
        ON CONFLICT DO NOTHING;
    """
    cursor.execute(insert_data_sql)
    print('✓ Données de test insérées')
    
    conn.commit()
    
    # Vérifier
    cursor.execute('SELECT COUNT(*) FROM starlink.starlink_client;')
    count = cursor.fetchone()[0]
    print(f'✓ Table créée avec {count} enregistrements')
    
    # Lister les données
    cursor.execute('''
        SELECT c.id, c.nom, c.type_client, tc.description, c.telephone, c.email 
        FROM starlink.starlink_client c
        LEFT JOIN starlink.starlink_type_client tc ON c.type_client = tc.id
        ORDER BY c.id;
    ''')
    rows = cursor.fetchall()
    print('\nDonnées dans la table:')
    for row in rows:
        print(f'  ID: {row[0]}, Nom: {row[1]}, Type: {row[3]}, Tel: {row[4]}, Email: {row[5]}')
    
    cursor.close()
    conn.close()
    print('\n✓ Connexion fermée')
    
except Exception as e:
    print(f'✗ Erreur: {e}')
    import traceback
    traceback.print_exc()