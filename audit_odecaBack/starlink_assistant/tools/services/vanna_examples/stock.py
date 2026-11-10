EXAMPLES = [
    {
        "question": "Affiche les quantites en stock par identifiant de type d'equipement",
        "sql": 'SELECT type_equipement_id, SUM(quantite) AS quantite_totale FROM "nyakiriza"."stock" GROUP BY type_equipement_id ORDER BY type_equipement_id;',
    },
    {
        "question": "Affiche les mouvements de stock les plus recents",
        "sql": 'SELECT mouvement_stock_id, type_equipement_id, type_mouvement_id, stock_avant, quantite_ajoute, stock_apres, date_mouvement FROM "nyakiriza"."mouvement_stock" ORDER BY date_mouvement DESC LIMIT 100;',
    },
    {
        "question": "Quel est l’état des stocks et des mouvements d’équipements Nyakiriza ?",
        "sql": 'SELECT COALESCE(s.type_equipement_id, m.type_equipement_id) AS type_equipement_id, s.quantite_totale, m.nombre_mouvements, m.dernier_mouvement FROM (SELECT type_equipement_id, SUM(quantite) AS quantite_totale FROM "nyakiriza"."stock" GROUP BY type_equipement_id) AS s FULL OUTER JOIN (SELECT type_equipement_id, COUNT(*) AS nombre_mouvements, MAX(date_mouvement) AS dernier_mouvement FROM "nyakiriza"."mouvement_stock" GROUP BY type_equipement_id) AS m ON m.type_equipement_id = s.type_equipement_id ORDER BY type_equipement_id;',
    },
]