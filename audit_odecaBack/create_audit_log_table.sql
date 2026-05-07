-- =====================================================
-- Script SQL pour créer la table starlink_audit_log
-- Système d'audit logging pour starlink_app
-- =====================================================

-- Supprimer la table si elle existe déjà (optionnel)
-- DROP TABLE IF EXISTS starlink.starlink_audit_log CASCADE;

-- Créer la table dans le schéma starlink
CREATE TABLE IF NOT EXISTS starlink.starlink_audit_log (
    -- Identifiant unique
    id BIGSERIAL PRIMARY KEY,

    -- Qui a fait l'action
    user_id BIGINT NULL REFERENCES admin_user(admin_id) ON DELETE SET NULL,
    username VARCHAR(150) NULL,

    -- Action réalisée
    action VARCHAR(50) NOT NULL CHECK (action IN ('CREATE', 'UPDATE', 'DELETE', 'LOGIN', 'LOGOUT', 'VIEW', 'EXPORT', 'IMPORT')),

    -- Objet concerné
    entity_type VARCHAR(100) NULL,
    entity_id VARCHAR(100) NULL,

    -- Détails de modification (format JSON)
    old_values JSONB NULL,
    new_values JSONB NULL,

    -- Contexte technique
    ip_address VARCHAR(45) NULL,
    user_agent TEXT NULL,

    -- Statut
    status VARCHAR(20) NOT NULL DEFAULT 'SUCCESS' CHECK (status IN ('SUCCESS', 'FAILED', 'PENDING')),

    -- Message ou erreur
    message TEXT NULL,

    -- Date
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- =====================================================
-- Créer les index pour optimiser les performances
-- =====================================================

-- Index sur la date de création (DESC pour les requêtes récentes)
CREATE INDEX IF NOT EXISTS idx_audit_log_created_at ON starlink.starlink_audit_log (created_at DESC);

-- Index sur l'utilisateur et la date
CREATE INDEX IF NOT EXISTS idx_audit_log_user_created ON starlink.starlink_audit_log (user_id, created_at DESC);

-- Index sur le type d'entité et l'ID
CREATE INDEX IF NOT EXISTS idx_audit_log_entity ON starlink.starlink_audit_log (entity_type, entity_id);

-- Index sur l'action et la date
CREATE INDEX IF NOT EXISTS idx_audit_log_action_created ON starlink.starlink_audit_log (action, created_at DESC);

-- Index sur le statut et la date
CREATE INDEX IF NOT EXISTS idx_audit_log_status_created ON starlink.starlink_audit_log (status, created_at DESC);

-- Index sur l'adresse IP (pour recherche de sécurité)
CREATE INDEX IF NOT EXISTS idx_audit_log_ip ON starlink.starlink_audit_log (ip_address);

-- Index sur le username (pour recherche rapide)
CREATE INDEX IF NOT EXISTS idx_audit_log_username ON starlink.starlink_audit_log (username);

-- Index GIN sur les champs JSONB pour recherche dans les valeurs
CREATE INDEX IF NOT EXISTS idx_audit_log_old_values_gin ON starlink.starlink_audit_log USING GIN (old_values);
CREATE INDEX IF NOT EXISTS idx_audit_log_new_values_gin ON starlink.starlink_audit_log USING GIN (new_values);

-- =====================================================
-- Commentaires sur la table et les colonnes
-- =====================================================

COMMENT ON TABLE starlink.starlink_audit_log IS 'Table d''audit pour tracer toutes les actions dans starlink_app';

COMMENT ON COLUMN starlink.starlink_audit_log.id IS 'Identifiant unique du log';
COMMENT ON COLUMN starlink.starlink_audit_log.user_id IS 'Référence à l''utilisateur ayant effectué l''action';
COMMENT ON COLUMN starlink.starlink_audit_log.username IS 'Nom d''utilisateur (conservé même si user supprimé)';
COMMENT ON COLUMN starlink.starlink_audit_log.action IS 'Type d''action effectuée (CREATE, UPDATE, DELETE, LOGIN, LOGOUT, VIEW, EXPORT, IMPORT)';
COMMENT ON COLUMN starlink.starlink_audit_log.entity_type IS 'Type d''entité concernée (nom du modèle)';
COMMENT ON COLUMN starlink.starlink_audit_log.entity_id IS 'ID de l''objet concerné';
COMMENT ON COLUMN starlink.starlink_audit_log.old_values IS 'Valeurs avant modification (format JSON)';
COMMENT ON COLUMN starlink.starlink_audit_log.new_values IS 'Valeurs après modification (format JSON)';
COMMENT ON COLUMN starlink.starlink_audit_log.ip_address IS 'Adresse IP de l''utilisateur (IPv4 ou IPv6)';
COMMENT ON COLUMN starlink.starlink_audit_log.user_agent IS 'User-Agent du navigateur/client';
COMMENT ON COLUMN starlink.starlink_audit_log.status IS 'Statut de l''opération (SUCCESS, FAILED, PENDING)';
COMMENT ON COLUMN starlink.starlink_audit_log.message IS 'Message descriptif ou erreur';
COMMENT ON COLUMN starlink.starlink_audit_log.created_at IS 'Date et heure de l''action';

-- =====================================================
-- Permissions (optionnel - ajuster selon vos besoins)
-- =====================================================

-- Donner les permissions de lecture à tous les utilisateurs
-- GRANT SELECT ON starlink.starlink_audit_log TO PUBLIC;

-- Donner les permissions d'insertion uniquement à l'application
-- GRANT INSERT ON starlink.starlink_audit_log TO your_app_user;

-- =====================================================
-- Fonction pour nettoyer les vieux logs (optionnel)
-- =====================================================

-- Fonction pour archiver/supprimer les logs de plus de X mois
CREATE OR REPLACE FUNCTION starlink.cleanup_old_audit_logs(months_to_keep INTEGER DEFAULT 12)
RETURNS INTEGER AS $$
DECLARE
    deleted_count INTEGER;
BEGIN
    DELETE FROM starlink.starlink_audit_log
    WHERE created_at < NOW() - (months_to_keep || ' months')::INTERVAL;

    GET DIAGNOSTICS deleted_count = ROW_COUNT;

    RETURN deleted_count;
END;
$$ LANGUAGE plpgsql;

COMMENT ON FUNCTION starlink.cleanup_old_audit_logs IS 'Supprime les logs d''audit plus anciens que X mois (par défaut 12 mois)';

-- =====================================================
-- Vue pour les statistiques d'audit (optionnel)
-- =====================================================

CREATE OR REPLACE VIEW starlink.v_audit_log_stats AS
SELECT
    DATE(created_at) as date,
    action,
    status,
    entity_type,
    COUNT(*) as count,
    COUNT(DISTINCT user_id) as unique_users,
    COUNT(DISTINCT ip_address) as unique_ips
FROM starlink.starlink_audit_log
GROUP BY DATE(created_at), action, status, entity_type
ORDER BY date DESC, count DESC;

COMMENT ON VIEW starlink.v_audit_log_stats IS 'Vue des statistiques d''audit par jour, action, statut et type d''entité';

-- =====================================================
-- Exemples de requêtes utiles
-- =====================================================

/*
-- 1. Voir les 10 dernières actions
SELECT id, username, action, entity_type, entity_id, status, created_at
FROM starlink.starlink_audit_log
ORDER BY created_at DESC
LIMIT 10;

-- 2. Voir toutes les actions d'un utilisateur
SELECT *
FROM starlink.starlink_audit_log
WHERE username = 'admin@odeca.com'
ORDER BY created_at DESC;

-- 3. Voir l'historique d'un objet spécifique
SELECT *
FROM starlink.starlink_audit_log
WHERE entity_type = 'starlink_abonnement_paiement'
  AND entity_id = '123'
ORDER BY created_at ASC;

-- 4. Voir les opérations échouées
SELECT *
FROM starlink.starlink_audit_log
WHERE status = 'FAILED'
ORDER BY created_at DESC;

-- 5. Statistiques par action
SELECT action, COUNT(*) as count
FROM starlink.starlink_audit_log
GROUP BY action
ORDER BY count DESC;

-- 6. Activité par jour (7 derniers jours)
SELECT DATE(created_at) as date, COUNT(*) as actions
FROM starlink.starlink_audit_log
WHERE created_at >= NOW() - INTERVAL '7 days'
GROUP BY DATE(created_at)
ORDER BY date DESC;

-- 7. Utilisateurs les plus actifs
SELECT username, COUNT(*) as actions
FROM starlink.starlink_audit_log
WHERE username IS NOT NULL
GROUP BY username
ORDER BY actions DESC
LIMIT 10;

-- 8. Rechercher dans les modifications (exemple: montant modifié)
SELECT *
FROM starlink.starlink_audit_log
WHERE new_values ? 'montant'
  AND (old_values->>'montant')::NUMERIC != (new_values->>'montant')::NUMERIC
ORDER BY created_at DESC;

-- 9. Nettoyer les logs de plus de 12 mois
SELECT starlink.cleanup_old_audit_logs(12);

-- 10. Voir les statistiques globales
SELECT * FROM starlink.v_audit_log_stats
WHERE date >= CURRENT_DATE - INTERVAL '30 days'
ORDER BY date DESC, count DESC;
*/

-- =====================================================
-- Fin du script
-- =====================================================

-- Afficher un message de confirmation
DO $$
BEGIN
    RAISE NOTICE 'Table starlink_audit_log créée avec succès !';
    RAISE NOTICE 'Index créés pour optimiser les performances.';
    RAISE NOTICE 'Fonction cleanup_old_audit_logs() disponible pour l''archivage.';
    RAISE NOTICE 'Vue v_audit_log_stats disponible pour les statistiques.';
END $$;
