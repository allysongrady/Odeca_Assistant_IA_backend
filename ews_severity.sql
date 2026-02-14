-- Création de la table ews_severity
CREATE TABLE IF NOT EXISTS ews_severity (
    severity_id SERIAL PRIMARY KEY,
    code VARCHAR(30),
    label VARCHAR(50),
    color VARCHAR(20)
);

-- Insertion des niveaux de sévérité par défaut
INSERT INTO ews_severity (code, label, color) VALUES
    ('LOW', 'Faible', 'green'),
    ('MEDIUM', 'Moyen', 'yellow'),
    ('HIGH', 'Élevé', 'orange'),
    ('CRITICAL', 'Critique', 'red')
ON CONFLICT (severity_id) DO NOTHING;
