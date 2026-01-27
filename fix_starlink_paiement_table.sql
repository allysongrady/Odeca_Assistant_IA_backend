-- Add the missing commentaire column to the starlink_abonnement_paiement table
ALTER TABLE starlink.starlink_abonnement_paiement 
ADD COLUMN commentaire character varying COLLATE pg_catalog."default";