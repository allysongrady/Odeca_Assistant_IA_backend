-- Création du schéma starlink s'il n'existe pas
CREATE SCHEMA IF NOT EXISTS starlink;

-- Création de la table starlink_type_client
DROP TABLE IF EXISTS starlink.starlink_type_client;

CREATE TABLE IF NOT EXISTS starlink.starlink_type_client (
    id integer NOT NULL GENERATED ALWAYS AS IDENTITY ( INCREMENT 1 START 1 MINVALUE 1 MAXVALUE 2147483647 CACHE 1 ),
    description character varying COLLATE pg_catalog."default",
    CONSTRAINT starlink_type_client_pkey PRIMARY KEY (id)
)
TABLESPACE pg_default;

-- Ajout de quelques données de test
INSERT INTO starlink.starlink_type_client (description) VALUES 
('Client Particulier'),
('Client Entreprise'),
('Client Gouvernement'),
('Client ONG');

-- Vérification
SELECT * FROM starlink.starlink_type_client;