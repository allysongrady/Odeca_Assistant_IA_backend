# Requirements Document

## Introduction

Ce document définit les exigences pour la conversion de scripts de scraping (X/Twitter et Facebook) en APIs Django REST Framework avec intégration d'un modèle IA pour la vérification de véracité des informations collectées.

## Glossaire

- **OSINT_System**: Le système de collecte et d'analyse d'informations open source
- **Social_Post**: Un post collecté depuis X ou Facebook
- **Scraper**: Le composant qui collecte les données depuis les réseaux sociaux
- **AI_Verifier**: Le modèle IA qui vérifie la véracité des informations
- **API_Endpoint**: Un point d'accès REST pour interagir avec le système
- **Duplicate_Check**: La vérification d'existence d'un post dans la base de données

## Requirements

### Requirement 1: Collecte de données depuis X (Twitter)

**User Story:** En tant qu'utilisateur du système OSINT, je veux collecter des posts depuis X/Twitter par mot-clé, afin d'analyser les informations publiques.

#### Acceptance Criteria

1. WHEN un utilisateur envoie une requête de scraping X avec un mot-clé, THE OSINT_System SHALL rechercher les tweets récents contenant ce mot-clé
2. WHEN un tweet est collecté, THE OSINT_System SHALL extraire l'ID du tweet, le texte complet, l'auteur et la date de publication
3. WHEN l'API X retourne une erreur 429 (trop de requêtes), THE OSINT_System SHALL retourner un message d'erreur approprié avec le temps d'attente
4. WHEN des tweets sont collectés, THE OSINT_System SHALL limiter les résultats à un maximum configurable (par défaut 100)
5. THE OSINT_System SHALL utiliser le Bearer Token de manière sécurisée via les variables d'environnement

### Requirement 2: Collecte de données depuis Facebook

**User Story:** En tant qu'utilisateur du système OSINT, je veux collecter des posts depuis Facebook par mot-clé, afin d'analyser les informations publiques.

#### Acceptance Criteria

1. WHEN un utilisateur envoie une requête de scraping Facebook avec un mot-clé, THE OSINT_System SHALL rechercher les posts publics contenant ce mot-clé
2. WHEN un post Facebook est collecté, THE OSINT_System SHALL extraire l'auteur, l'URL de l'auteur, la date, le texte complet et le texte nettoyé
3. WHEN le scraping Facebook est lancé, THE OSINT_System SHALL gérer automatiquement la connexion avec les credentials fournis
4. WHEN des posts Facebook sont collectés, THE OSINT_System SHALL nettoyer le texte en supprimant les répétitions, les bruits d'interface et les caractères parasites
5. WHEN le scraping Facebook détecte des doublons pendant la collecte, THE OSINT_System SHALL ignorer les posts déjà vus dans la session

### Requirement 3: Stockage unifié des posts

**User Story:** En tant que développeur, je veux un modèle de données unique pour stocker les posts de toutes les sources, afin de simplifier la gestion et l'analyse.

#### Acceptance Criteria

1. THE OSINT_System SHALL stocker tous les posts dans un modèle Social_Post unique
2. WHEN un post est sauvegardé, THE OSINT_System SHALL inclure un champ "source" indiquant l'origine (facebook ou twitter)
3. WHEN un post est sauvegardé, THE OSINT_System SHALL inclure les champs: post_id, author, author_url, content, full_text, published_date, scraped_at, keyword, source
4. THE OSINT_System SHALL utiliser un identifiant unique composite basé sur post_id et source pour éviter les doublons
5. WHEN un post est créé, THE OSINT_System SHALL générer automatiquement les timestamps created_at et updated_at

### Requirement 4: Vérification des doublons

**User Story:** En tant qu'utilisateur du système, je veux éviter de stocker des posts en double, afin de maintenir l'intégrité des données.

#### Acceptance Criteria

1. WHEN un nouveau post est soumis pour sauvegarde, THE OSINT_System SHALL vérifier si un post avec le même post_id et source existe déjà
2. IF un doublon est détecté, THEN THE OSINT_System SHALL ignorer l'insertion et retourner un message indiquant que le post existe déjà
3. WHEN la vérification de doublon est effectuée, THE OSINT_System SHALL utiliser un index de base de données pour optimiser la performance
4. WHEN un post existant est détecté, THE OSINT_System SHALL optionnellement mettre à jour le champ updated_at sans modifier les autres données

### Requirement 5: API REST pour le scraping X

**User Story:** En tant qu'application cliente, je veux une API REST pour déclencher le scraping X, afin d'intégrer cette fonctionnalité dans mon workflow.

#### Acceptance Criteria

1. THE OSINT_System SHALL exposer un endpoint POST /api/osint/scrape/twitter/
2. WHEN une requête POST est reçue, THE OSINT_System SHALL accepter les paramètres: keyword (requis), max_results (optionnel, défaut 100)
3. WHEN le scraping est terminé, THE OSINT_System SHALL retourner un JSON contenant: nombre de posts collectés, nombre de nouveaux posts, nombre de doublons, liste des posts
4. IF une erreur survient pendant le scraping, THEN THE OSINT_System SHALL retourner un code HTTP 500 avec un message d'erreur détaillé
5. THE OSINT_System SHALL valider que le keyword n'est pas vide avant de lancer le scraping

### Requirement 6: API REST pour le scraping Facebook

**User Story:** En tant qu'application cliente, je veux une API REST pour déclencher le scraping Facebook, afin d'intégrer cette fonctionnalité dans mon workflow.

#### Acceptance Criteria

1. THE OSINT_System SHALL exposer un endpoint POST /api/osint/scrape/facebook/
2. WHEN une requête POST est reçue, THE OSINT_System SHALL accepter les paramètres: keyword (requis), max_results (optionnel, défaut 30)
3. WHEN le scraping est terminé, THE OSINT_System SHALL retourner un JSON contenant: nombre de posts collectés, nombre de nouveaux posts, nombre de doublons, liste des posts
4. IF une erreur survient pendant le scraping, THEN THE OSINT_System SHALL retourner un code HTTP 500 avec un message d'erreur détaillé
5. THE OSINT_System SHALL exécuter le scraping Facebook de manière asynchrone pour éviter les timeouts HTTP

### Requirement 7: Vérification de véracité par IA

**User Story:** En tant qu'analyste, je veux qu'un modèle IA vérifie automatiquement la véracité des posts collectés, afin d'identifier les informations potentiellement fausses.

#### Acceptance Criteria

1. THE OSINT_System SHALL intégrer un modèle AI_Verifier pour analyser le contenu des posts
2. WHEN un post est analysé, THE AI_Verifier SHALL retourner un score de véracité entre 0 et 1
3. WHEN un post est analysé, THE AI_Verifier SHALL fournir une explication textuelle de son évaluation
4. WHEN un post est sauvegardé, THE OSINT_System SHALL stocker le score de véracité et l'explication dans le modèle Social_Post
5. THE OSINT_System SHALL permettre de désactiver la vérification IA via une configuration

### Requirement 8: API REST pour la vérification IA

**User Story:** En tant qu'application cliente, je veux une API pour vérifier la véracité d'un post existant, afin de ré-analyser les données.

#### Acceptance Criteria

1. THE OSINT_System SHALL exposer un endpoint POST /api/osint/verify/{post_id}/
2. WHEN une requête de vérification est reçue, THE OSINT_System SHALL récupérer le post depuis la base de données
3. WHEN le post est trouvé, THE AI_Verifier SHALL analyser son contenu et mettre à jour les champs de véracité
4. IF le post n'existe pas, THEN THE OSINT_System SHALL retourner un code HTTP 404
5. WHEN la vérification est terminée, THE OSINT_System SHALL retourner le post mis à jour avec les nouveaux scores

### Requirement 9: API REST pour la consultation des posts

**User Story:** En tant qu'application cliente, je veux consulter les posts collectés avec filtres et pagination, afin d'analyser les données.

#### Acceptance Criteria

1. THE OSINT_System SHALL exposer un endpoint GET /api/osint/posts/
2. WHEN une requête GET est reçue, THE OSINT_System SHALL supporter les filtres: source, keyword, date_from, date_to, min_veracity_score
3. WHEN une requête GET est reçue, THE OSINT_System SHALL supporter la pagination avec les paramètres: page, page_size
4. WHEN des posts sont retournés, THE OSINT_System SHALL inclure tous les champs du modèle Social_Post
5. THE OSINT_System SHALL trier les résultats par date de publication décroissante par défaut

### Requirement 10: Optimisation des performances

**User Story:** En tant qu'administrateur système, je veux que le système soit optimisé pour gérer de gros volumes de données, afin d'assurer la scalabilité.

#### Acceptance Criteria

1. THE OSINT_System SHALL utiliser des index de base de données sur les champs: post_id, source, keyword, published_date
2. WHEN le scraping Facebook est lancé, THE OSINT_System SHALL utiliser un système de cache pour les sessions de navigateur
3. WHEN plusieurs requêtes de scraping sont reçues, THE OSINT_System SHALL utiliser une file d'attente (Celery) pour traiter les tâches de manière asynchrone
4. THE OSINT_System SHALL limiter le nombre de requêtes simultanées vers les APIs externes pour éviter les blocages
5. WHEN des posts sont insérés en masse, THE OSINT_System SHALL utiliser bulk_create pour optimiser les performances

### Requirement 11: Gestion des erreurs et logging

**User Story:** En tant qu'administrateur système, je veux un logging détaillé des opérations, afin de diagnostiquer les problèmes.

#### Acceptance Criteria

1. THE OSINT_System SHALL logger toutes les requêtes de scraping avec: timestamp, keyword, source, nombre de résultats
2. IF une erreur survient, THEN THE OSINT_System SHALL logger le stack trace complet
3. WHEN une API externe retourne une erreur, THE OSINT_System SHALL logger le code d'erreur et le message
4. THE OSINT_System SHALL utiliser différents niveaux de log: DEBUG, INFO, WARNING, ERROR
5. THE OSINT_System SHALL permettre de configurer le niveau de log via les settings Django

### Requirement 12: Sécurité et configuration

**User Story:** En tant qu'administrateur système, je veux que les credentials et tokens soient sécurisés, afin de protéger les accès.

#### Acceptance Criteria

1. THE OSINT_System SHALL stocker tous les credentials (tokens, passwords) dans des variables d'environnement
2. THE OSINT_System SHALL ne jamais logger ou exposer les credentials dans les réponses API
3. WHEN l'API est appelée, THE OSINT_System SHALL vérifier l'authentification de l'utilisateur
4. THE OSINT_System SHALL utiliser Django REST Framework permissions pour contrôler l'accès aux endpoints
5. THE OSINT_System SHALL permettre de configurer les limites de rate limiting par utilisateur

