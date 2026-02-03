#!/usr/bin/env python
"""
Script pour créer les tables de messagerie Starlink
"""

import os
import django
from django.db import connection

# Configuration Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'audit_odecaBack.settings')
django.setup()

def create_messagerie_tables():
    """Crée les tables de messagerie"""
    
    sql_commands = [
        # Création des séquences
        """
        CREATE SEQUENCE IF NOT EXISTS starlink.starlink_messagerie_id_seq
            INCREMENT 1
            START 1
            MINVALUE 1
            MAXVALUE 9223372036854775807
            CACHE 1;
        """,
        
        """
        CREATE SEQUENCE IF NOT EXISTS starlink.starlink_messagerie_cibles_id_seq
            INCREMENT 1
            START 1
            MINVALUE 1
            MAXVALUE 9223372036854775807
            CACHE 1;
        """,
        
        # Table starlink_messagerie
        """
        CREATE TABLE IF NOT EXISTS starlink.starlink_messagerie (
            id bigint NOT NULL DEFAULT nextval('starlink.starlink_messagerie_id_seq'::regclass),
            objet character varying(255) NOT NULL,
            contenu text NOT NULL,
            nature character varying(50),
            path character varying(255),
            statut character varying(20) DEFAULT 'brouillon',
            priorite character varying(10) DEFAULT 'normale',
            nom_expediteur character varying(255),
            email_expediteur character varying(255),
            date_envoi timestamp with time zone,
            auteur_id bigint,
            CONSTRAINT starlink_messagerie_pkey PRIMARY KEY (id)
        );
        """,
        
        # Table starlink_messagerie_cibles
        """
        CREATE TABLE IF NOT EXISTS starlink.starlink_messagerie_cibles (
            id bigint NOT NULL DEFAULT nextval('starlink.starlink_messagerie_cibles_id_seq'::regclass),
            message_id bigint NOT NULL,
            type_cible character varying(50) NOT NULL,
            cible_id bigint NOT NULL,
            statut_envoi character varying(20) DEFAULT 'non_envoye',
            date_envoi timestamp with time zone,
            erreur text,
            CONSTRAINT starlink_messagerie_cibles_pkey PRIMARY KEY (id),
            CONSTRAINT starlink_messagerie_cibles_message_id_fkey FOREIGN KEY (message_id)
                REFERENCES starlink.starlink_messagerie (id) MATCH SIMPLE
                ON UPDATE NO ACTION
                ON DELETE CASCADE
        );
        """,
        
        # Index sur date_envoi
        """
        CREATE INDEX IF NOT EXISTS idx_msg_date_envoi
            ON starlink.starlink_messagerie USING btree (date_envoi ASC NULLS LAST);
        """,
        
        # Index sur message_id
        """
        CREATE INDEX IF NOT EXISTS idx_msg_cibles_message
            ON starlink.starlink_messagerie_cibles USING btree (message_id ASC NULLS LAST);
        """,
        
        # Associer les séquences aux tables
        """
        ALTER SEQUENCE starlink.starlink_messagerie_id_seq 
            OWNED BY starlink.starlink_messagerie.id;
        """,
        
        """
        ALTER SEQUENCE starlink.starlink_messagerie_cibles_id_seq 
            OWNED BY starlink.starlink_messagerie_cibles.id;
        """
    ]
    
    with connection.cursor() as cursor:
        for i, sql in enumerate(sql_commands, 1):
            try:
                print(f"Exécution de la commande {i}/{len(sql_commands)}...")
                cursor.execute(sql)
                print(f"✓ Commande {i} exécutée avec succès")
            except Exception as e:
                print(f"✗ Erreur lors de l'exécution de la commande {i}: {e}")
                # Continue avec les autres commandes
    
    print("\n=== Vérification des tables créées ===")
    
    # Vérifier que les tables existent
    verification_queries = [
        "SELECT COUNT(*) FROM information_schema.tables WHERE table_schema = 'starlink' AND table_name = 'starlink_messagerie'",
        "SELECT COUNT(*) FROM information_schema.tables WHERE table_schema = 'starlink' AND table_name = 'starlink_messagerie_cibles'"
    ]
    
    with connection.cursor() as cursor:
        for query in verification_queries:
            cursor.execute(query)
            count = cursor.fetchone()[0]
            table_name = query.split("'")[-2]  # Extraire le nom de la table
            if count > 0:
                print(f"✓ Table {table_name} créée avec succès")
            else:
                print(f"✗ Table {table_name} non trouvée")

if __name__ == "__main__":
    print("=== Création des tables de messagerie Starlink ===")
    create_messagerie_tables()
    print("=== Terminé ===")