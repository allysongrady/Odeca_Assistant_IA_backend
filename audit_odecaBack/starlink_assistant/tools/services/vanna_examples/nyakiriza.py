EXAMPLES = [
    {
        "question": "Combien d'agents sont enregistres dans Nyakiriza ?",
        "sql": 'SELECT COUNT(*) AS total_agents FROM "nyakiriza"."agents";',
    },
    {
        "question": "Repartis les agents par statut",
        "sql": 'SELECT statut, COUNT(*) AS total_agents FROM "nyakiriza"."agents" GROUP BY statut ORDER BY total_agents DESC;',
    },
    {
        "question": "Liste les agents avec le nom de leur fonction",
        "sql": 'SELECT a.id, a.nom, a.prenom, f.nom AS fonction FROM "nyakiriza"."agents" AS a LEFT JOIN "nyakiriza"."fonctions" AS f ON a.fonction_id = f.id ORDER BY a.nom, a.prenom;',
    },
    {
        "question": "Liste les agents et leurs equipes",
        "sql": 'SELECT a.id, a.nom, a.prenom, e.nom_equipe, aa.est_resp FROM "nyakiriza"."affectations_agents" AS aa JOIN "nyakiriza"."agents" AS a ON aa.agent_id = a.id JOIN "nyakiriza"."equipes" AS e ON aa.equipe_id = e.id ORDER BY e.nom_equipe, a.nom;',
    },
    {
        "question": "Compte les agents affectes a chaque equipe",
        "sql": 'SELECT e.id, e.nom_equipe, COUNT(aa.agent_id) AS nombre_agents FROM "nyakiriza"."equipes" AS e LEFT JOIN "nyakiriza"."affectations_agents" AS aa ON aa.equipe_id = e.id GROUP BY e.id, e.nom_equipe ORDER BY nombre_agents DESC;',
    },
    {
        "question": "Liste les agents qui ne sont affectes a aucune equipe",
        "sql": 'SELECT a.id, a.nom, a.prenom FROM "nyakiriza"."agents" AS a WHERE NOT EXISTS (SELECT 1 FROM "nyakiriza"."affectations_agents" AS aa WHERE aa.agent_id = a.id) ORDER BY a.nom;',
    },
    {
        "question": "Affiche les competences de chaque agent",
        "sql": 'SELECT a.id, a.nom, a.prenom, c.nom AS competence, c.descr FROM "nyakiriza"."agents_competences" AS ac JOIN "nyakiriza"."agents" AS a ON ac.agent_id = a.id JOIN "nyakiriza"."competences" AS c ON ac.competence_id = c.id ORDER BY a.nom, c.nom;',
    },
    {
        "question": "Compte le nombre d'agents par competence",
        "sql": 'SELECT c.id, c.nom, COUNT(ac.agent_id) AS nombre_agents FROM "nyakiriza"."competences" AS c LEFT JOIN "nyakiriza"."agents_competences" AS ac ON ac.competence_id = c.id GROUP BY c.id, c.nom ORDER BY nombre_agents DESC;',
    },
    {
        "question": "Affiche les commandes avec leur statut",
        "sql": 'SELECT c.commande_id, c.reference, c.date_commande, c.date_livraison_prevue, s.description AS statut FROM "nyakiriza"."commande" AS c JOIN "nyakiriza"."statut_commande" AS s ON c.statut_commande_id = s.statut_commande_id ORDER BY c.date_commande DESC;',
    },
    {
        "question": "Compte les commandes par statut",
        "sql": 'SELECT s.description AS statut, COUNT(c.commande_id) AS nombre_commandes FROM "nyakiriza"."statut_commande" AS s LEFT JOIN "nyakiriza"."commande" AS c ON c.statut_commande_id = s.statut_commande_id GROUP BY s.statut_commande_id, s.description ORDER BY nombre_commandes DESC;',
    },
    {
        "question": "Affiche les commandes triees par date de livraison prevue",
        "sql": 'SELECT commande_id, reference, date_commande, date_livraison_prevue, quantite FROM "nyakiriza"."commande" ORDER BY date_livraison_prevue NULLS LAST LIMIT 100;',
    },
    {
        "question": "Resume les quantites en stock par identifiant de type d'equipement",
        "sql": 'SELECT type_equipement_id, SUM(quantite) AS quantite_totale FROM "nyakiriza"."stock" GROUP BY type_equipement_id ORDER BY type_equipement_id;',
    },
    {
        "question": "Affiche les lignes de stock dont la quantite est nulle",
        "sql": 'SELECT stock_id, type_equipement_id, quantite, created_at FROM "nyakiriza"."stock" WHERE quantite = 0 ORDER BY created_at DESC;',
    },
    {
        "question": "Affiche les equipements dont la garantie est expiree",
        "sql": 'SELECT id, numero_serie, numero_kit, statut_id, date_fin_garantie FROM "nyakiriza"."equipements" WHERE date_fin_garantie < CURRENT_DATE ORDER BY date_fin_garantie;',
    },
    {
        "question": "Affiche les equipements par identifiant de statut",
        "sql": 'SELECT statut_id, COUNT(*) AS nombre_equipements FROM "nyakiriza"."equipements" GROUP BY statut_id ORDER BY nombre_equipements DESC;',
    },
    {
        "question": "Affiche les mouvements de stock des 30 derniers jours",
        "sql": 'SELECT mouvement_stock_id, type_equipement_id, type_mouvement_id, stock_avant, quantite_ajoute, stock_apres, date_mouvement FROM "nyakiriza"."mouvement_stock" WHERE date_mouvement >= CURRENT_DATE - INTERVAL \'30 days\' ORDER BY date_mouvement DESC;',
    },
    {
        "question": "Affiche les mouvements de stock avec la reference de commande",
        "sql": 'SELECT m.mouvement_stock_id, m.date_mouvement, m.quantite_ajoute, m.stock_avant, m.stock_apres, c.reference FROM "nyakiriza"."mouvement_stock" AS m JOIN "nyakiriza"."commande" AS c ON m.commande_id = c.commande_id ORDER BY m.date_mouvement DESC;',
    },
    {
        "question": "Liste les installations avec leur site",
        "sql": 'SELECT i.installation_id, i.date_installation, i.numero_kit, sr.nom_reference, s.nom AS site FROM "nyakiriza"."installation" AS i JOIN "nyakiriza"."site_reference" AS sr ON i.site_reference_id = sr.site_reference_id JOIN "nyakiriza"."site" AS s ON sr.site_id = s.site_id ORDER BY i.date_installation DESC;',
    },
    {
        "question": "Compte les installations par site",
        "sql": 'SELECT s.site_id, s.nom AS site, COUNT(i.installation_id) AS nombre_installations FROM "nyakiriza"."site" AS s JOIN "nyakiriza"."site_reference" AS sr ON sr.site_id = s.site_id LEFT JOIN "nyakiriza"."installation" AS i ON i.site_reference_id = sr.site_reference_id GROUP BY s.site_id, s.nom ORDER BY nombre_installations DESC;',
    },
    {
        "question": "Affiche les fiches d'acceptation avec leur decision",
        "sql": 'SELECT f.fiche_id, f.date_collecte, f.statut, f.decision_acceptation, d.libelle AS decision FROM "nyakiriza"."fiche_acceptation" AS f LEFT JOIN "nyakiriza"."ref_decision_acceptation" AS d ON f.decision_acceptation = d.code ORDER BY f.date_collecte DESC LIMIT 100;',
    },
    {
        "question": "Compte les fiches d'acceptation par decision",
        "sql": 'SELECT decision_acceptation, COUNT(*) AS nombre_fiches FROM "nyakiriza"."fiche_acceptation" GROUP BY decision_acceptation ORDER BY nombre_fiches DESC;',
    },
    {
        "question": "Affiche les reponses de controle avec le libelle du controle",
        "sql": 'SELECT r.fiche_id, c.libelle_controle, r.resultat, r.observation, r.action_corrective FROM "nyakiriza"."controle_reponse" AS r JOIN "nyakiriza"."controle_catalogue" AS c ON r.controle_id = c.controle_id ORDER BY r.fiche_id, c.ordre_affichage;',
    },
    {
        "question": "Compte les resultats de controle par fiche",
        "sql": 'SELECT fiche_id, resultat, COUNT(*) AS total FROM "nyakiriza"."controle_reponse" GROUP BY fiche_id, resultat ORDER BY fiche_id, resultat;',
    },
    {
        "question": "Affiche le taux de completude des fiches",
        "sql": 'SELECT fiche_id, controles_attendus, controles_renseignes, photos_obligatoires, photos_obligatoires_recues, signatures_attendues, signatures_recues FROM "nyakiriza"."v_completude_fiche" ORDER BY fiche_id DESC LIMIT 100;',
    },
    {
        "question": "Affiche le resume des fiches avec province, district, commune et site",
        "sql": 'SELECT fiche_id, date_collecte, province, district, commune, site, statut, decision_acceptation FROM "nyakiriza"."v_fiche_resume" ORDER BY date_collecte DESC LIMIT 100;',
    },
    {
        "question": "Compte les photos associees a chaque fiche",
        "sql": 'SELECT fiche_id, COUNT(*) AS nombre_photos FROM "nyakiriza"."photo_acceptation" GROUP BY fiche_id ORDER BY nombre_photos DESC;',
    },
    {
        "question": "Compte les signatures associees a chaque fiche",
        "sql": 'SELECT fiche_id, COUNT(*) AS nombre_signatures FROM "nyakiriza"."signature_acceptation" GROUP BY fiche_id ORDER BY nombre_signatures DESC;',
    },
    {
        "question": "Resume les actions du journal d'audit",
        "sql": 'SELECT entite, action, COUNT(*) AS nombre_actions FROM "nyakiriza"."journal_audit" GROUP BY entite, action ORDER BY nombre_actions DESC;',
    },
    {
        "question": "Affiche les donnees ODK d'installation qui ne sont pas encore traitees",
        "sql": 'SELECT id_json, traite, date_insertion FROM "nyakiriza"."installation_kit_starlink_json" WHERE traite = 0 ORDER BY date_insertion DESC LIMIT 100;',
    },
    {
        "question": "Affiche les sites avec leur commune",
        "sql": 'SELECT s.site_id, s.nom AS site, s.type_site, c.nom AS commune FROM "nyakiriza"."site" AS s JOIN "nyakiriza"."commune" AS c ON s.commune_id = c.commune_id ORDER BY s.nom;',
    },
    {
        "question": "Affiche les communes avec leur district et province",
        "sql": 'SELECT c.commune_id, c.nom AS commune, d.nom AS district, p.nom AS province FROM "nyakiriza"."commune" AS c JOIN "nyakiriza"."district" AS d ON c.district_id = d.district_id JOIN "nyakiriza"."province" AS p ON d.province_id = p.province_id ORDER BY p.nom, d.nom, c.nom;',
    },
    {
        "question": "Compte les fournisseurs actifs",
        "sql": 'SELECT COUNT(*) AS nombre_fournisseurs_actifs FROM "nyakiriza"."fournisseur" WHERE actif IS TRUE;',
    },
]