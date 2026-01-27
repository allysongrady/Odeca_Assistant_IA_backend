-- Table: starlink.starlink_abonnement_paiement
-- DROP TABLE IF EXISTS starlink.starlink_abonnement_paiement;

CREATE TABLE IF NOT EXISTS starlink.starlink_abonnement_paiement
(
    id integer NOT NULL GENERATED ALWAYS AS IDENTITY ( INCREMENT 1 START 1 MINVALUE 1 MAXVALUE 2147483647 CACHE 1 ),
    date_insertion timestamp without time zone,
    client_id integer,
    code_client character varying COLLATE pg_catalog."default",
    date_debut date,
    date_fin date,
    montant double precision,
    path character varying COLLATE pg_catalog."default",
    commentaire character varying COLLATE pg_catalog."default",  -- This was missing in your original script
    user_id integer,
    CONSTRAINT starlink_paiement_pkey PRIMARY KEY (id)
)
TABLESPACE pg_default;

ALTER TABLE IF EXISTS starlink.starlink_abonnement_paiement
    OWNER to remote_user;