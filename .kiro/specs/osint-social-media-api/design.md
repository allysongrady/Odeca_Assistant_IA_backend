# Design Document: OSINT Social Media API

## Overview

Ce document décrit le design d'un système OSINT (Open Source Intelligence) pour collecter, stocker et analyser des posts depuis X/Twitter et Facebook. Le système expose des APIs REST Django pour déclencher le scraping, vérifier la véracité des informations via un modèle IA, et consulter les données collectées.

### Objectifs principaux

1. Convertir les scripts de scraping existants en services API réutilisables
2. Unifier le stockage des posts de différentes sources
3. Optimiser les performances avec des index, du caching et du traitement asynchrone
4. Intégrer un modèle IA pour évaluer la véracité des informations
5. Fournir des APIs REST complètes pour l'intégration avec d'autres systèmes

## Architecture

### Architecture globale

```
┌─────────────────┐
│  Client Apps    │
└────────┬────────┘
         │ HTTP/REST
         ▼
┌─────────────────────────────────────┐
│     Django REST Framework           │
│  ┌──────────────────────────────┐  │
│  │   API Views & Serializers    │  │
│  └──────────────┬───────────────┘  │
│                 │                   │
│  ┌──────────────▼───────────────┐  │
│  │   Business Logic Layer       │  │
│  │  - Scraper Services          │  │
│  │  - AI Verification Service   │  │
│  │  - Duplicate Check Service   │  │
│  └──────────────┬───────────────┘  │
│                 │                   │
│  ┌──────────────▼───────────────┐  │
│  │   Data Access Layer          │  │
│  │  - Django ORM Models         │  │
│  └──────────────┬───────────────┘  │
└─────────────────┼───────────────────┘
                  │
         ┌────────┴────────┐
         │                 │
    ┌────▼─────┐    ┌─────▼──────┐
    │PostgreSQL│    │   Celery   │
    │ Database │    │   Queue    │
    └──────────┘    └────────────┘
         │
    ┌────▼─────────────────┐
    │  External APIs       │
    │  - Twitter API       │
    │  - Facebook (Scrape) │
    └──────────────────────┘
```

### Composants principaux

1. **API Layer**: Django REST Framework views et serializers
2. **Service Layer**: Logique métier pour scraping, vérification IA, gestion des doublons
3. **Data Layer**: Modèles Django ORM et accès base de données
4. **Task Queue**: Celery pour traitement asynchrone des tâches longues
5.**External Integrations**: Clients pour Twitter API et scraping Facebook

## Components and Interfaces

### 1. Models (Data Layer)

#### SocialPost Model

```python
class SocialPost(models.Model):
    """Modèle unifié pour stocker les posts de toutes les sources sociales"""

    # Identifiants
    id = models.BigAutoField(primary_key=True)
    post_id = models.CharField(max_length=255, db_index=True)
    source = models.CharField(
        max_length=20,
        choices=[('twitter', 'Twitter'), ('facebook', 'Facebook')],
        db_index=True
    )

    # Contenu
    author = models.CharField(max_length=255)
    author_url = models.URLField(null=True, blank=True)
    content = models.TextField()  # Texte principal/nettoyé
    full_text = models.TextField()  # Texte complet original

    # Métadonnées
    keyword = models.CharField(max_length=255, db_index=True)
    published_date = models.DateTimeField(null=True, blank=True, db_index=True)
    scraped_at = models.DateTimeField(auto_now_add=True)

    # Vérification IA
    veracity_score = models.FloatField(null=True, blank=True)
    veracity_explanation = models.TextField(null=True, blank=True)
    verified_at = models.DateTimeField(null=True, blank=True)

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'osint_social_posts'
        unique_together = [['post_id', 'source']]
        indexes = [
            models.Index(fields=['post_id', 'source']),
            models.Index(fields=['keyword', 'source']),
            models.Index(fields=['-published_date']),
            models.Index(fields=['veracity_score']),
        ]
```

### 2. Serializers

#### SocialPostSerializer

```python
class SocialPostSerializer(serializers.ModelSerializer):
    """Serializer pour le modèle SocialPost"""

    class Meta:
        model = SocialPost
        fields = [
            'id', 'post_id', 'source', 'author', 'author_url',
            'content', 'full_text', 'keyword', 'published_date',
            'scraped_at', 'veracity_score', 'veracity_explanation',
            'verified_at', 'created_at', 'updated_at'
        ]
        read_only_fi
s de scraping"""
    total_collected = serializers.IntegerField()
    new_posts = serializers.IntegerField()
    duplicates = serializers.IntegerField()
    posts = SocialPostSerializer(many=True)
```

### 3. Services

#### TwitterScraperService

```python
class TwitterScraperService:
    """Service pour scraper Twitter/X"""

    def __init__(self):
        self.client = tweepy.Client(bearer_token=settings.TWITTER_BEARER_TOKEN)

    def scrape_tweets(self, keyword: str, max_results: int = 100) -> List[Dict]:
        """
        Scrape les tweets récents pour un mot-clé donné

        Args:
            keyword: Le mot-clé à rechercher
            max_results: Nombre maximum de résultats

        Returns:
            Liste de dictionnaires contenant les données des tweets

        Raises:
            TooManyRequestsError: Si rate limit atteint
            TwitterAPIError: Pour autres erreurs API
        """
        pass

    def parse_tweet(self, tweet) -> Dict:
        """Parse un tweet en dictionnaire standardisé"""
        pass
```

#### FacebookScraperService

```python
class FacebookScraperService:
    """Service pour scraper Facebook"""

    def __init__(self):
        self.session_dir = settings.FACEBOOK_SESSION_DIR
        self.email = settings.FACEBOOK_EMAIL
        self.password = settings.FACEBOOK_PASSWORD

    def scrape_posts(self, keyword: str, max_results: int = 30) -> List[Dict]:
        """
        Scrape les posts Facebook pour un mot-clé donné

        Args:
            keyword: Le mot-clé à rechercher
            max_results: Nombre maximum de résultats

        Returns:
            Liste de dictionnaires contenant les données des posts
        """
        pass

    def clean_text(self, text: str) -> str:
        """Nettoie le texte Facebook des bruits et répétitions"""
        pass

    def extract_post_data(self, post_element) -> Dict:
        """Extrait les données
         - score: float entre 0 et 1 (0=faux, 1=vrai)
            - explanation: str expliquant l'évaluation
        """
        pass

    def _load_model(self):
        """Charge le modèle IA"""
        pass
```

#### DuplicateCheckService

```python
class DuplicateCheckService:
    """Service pour vérifier les doublons"""

    @staticmethod
    def exists(post_id: str, source: str) -> bool:
        """
        Vérifie si un post existe déjà

        Args:
            post_id: L'ID du post
            source: La source (twitter/facebook)

        Returns:
            True si le post existe, False sinon
        """
        return SocialPost.objects.filter(
            post_id=post_id,
            source=source
        ).exists()

    @staticmethod
    def get_or_none(post_id: str, source: str) -> Optional[SocialPost]:
        """Récupère un post existant ou None"""
        try:
            return SocialPost.objects.get(post_id=post_id, source=source)
        except SocialPost.DoesNotExist:
            return None
```

### 4. API Views

#### TwitterScrapingView

```python
class TwitterScrapingView(APIView):
    """
    POST /api/osint/scrape/twitter/

    Déclenche le scraping de Twitter pour un mot-clé
    """
    permission_classes = [IsAuthenticated]

    def post(self, request):
        """
        Scrape Twitter et sauvegarde les posts

        Request Body:
            {
                "keyword": "m23",
                "max_results": 100
            }

        Response:
            {
                "total_collected": 95,
                "new_posts": 80,
                "duplicates": 15,
                "posts": [...]
            }
        """
        pass
```

#### FacebookScrapingView

```python
class FacebookScrapingView(APIView):
    """
    POST /api/osint/scrape/facebook/

    Déclenche le scraping de Facebook pour un mot-clé (asynchrone)
    """
    permission_classes = [IsAuthenticated]

    def post(self, request):
        """
        Lance une tâche Celery pour scraper Facebook

        Request Body:
            {
                "keyword": "m23",
                "max_results": 30
            }

        Response:
            {
                "task_id": "abc-123-def",
                "status": "pending",
                "message": "Scraping task started"
            }
        """
        pass
```

#### PostListView

```python
class PostListView(ListAPIView):
    """
    GET /api/osint/posts/

    Liste les posts avec filtres et pagination
    """
    serializer_class = SocialPostSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['source', 'keyword', 'published_date']
    ordering_fields = ['published_date', 'veracity_score', 'created_at']
    ordering = ['-published_date']
    pagination_class = PageNumberPagination
```

#### VerifyPostView

```python
class VerifyPostView(APIView):
    """
    POST /api/osint/verify/{post_id}/

    Vérifie la véracité d'un post existant
    """
    permission_classes = [IsAuthenticated]

    def post(self, request, post_id):
        """
        Analyse un post avec le modèle IA

        Response:
            {
                "id": 123,
                "veracity_score": 0.75,
                "veracity_explanation": "...",
                "verified_at": "2026-01-16T10:30:00Z"

CREATE TABLE osint_social_posts (
    id BIGSERIAL PRIMARY KEY,
    post_id VARCHAR(255) NOT NULL,
    source VARCHAR(20) NOT NULL,
    author VARCHAR(255) NOT NULL,
    author_url TEXT,
    content TEXT NOT NULL,
    full_text TEXT NOT NULL,
    keyword VARCHAR(255) NOT NULL,
    published_date TIMESTAMP,
    scraped_at TIMESTAMP NOT NULL DEFAULT NOW(),
    veracity_score FLOAT,
    veracity_explanation TEXT,
    verified_at TIMESTAMP,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW(),

    UNIQUE(post_id, source)
);

CREATE INDEX idx_post_source ON osint_social_posts(post_id, source);
CREATE INDEX idx_keyword_source ON osint_social_posts(keyword, source);
CREATE INDEX idx_published_date ON osint_social_posts(published_date DESC);
CREATE INDEX idx_veracity_score ON osint_social_posts(veracity_score);
```

### Relations et contraintes

- **Contrainte unique**: (post_id, source) pour éviter les doublons
- **Index composites**: Pour optimiser les requêtes fréquentes
- **Champs nullable**: author_url, published_date, veracity_score, veracity_explanation, verified_at

## Correctness Properties

*Une propriété est une caractéristique ou un comportement qui doit être vrai pour toutes les exécutions valides d'un système - essentiellement, une déclaration formelle sur ce que le système doit faire. Les propriétés servent de pont entre les spécifications lisibles par l'homme et les garanties de correctness vérifiables par machine.*

### Property 1: Scraping recherche le mot-clé fourni

*Pour tout* mot-clé valide (non vide), lorsqu'une requête de scraping est effectuée, le système doit tenter de rechercher ce mot-clé via l'API appropriée (Twitter ou Facebook).

**Validates: Requirements 1.1, 2.1**

### Property 2: Extraction complète des champs requis

*Pour tout* post collecté (Twitter ou Facebook), le système doit extraire tous les champs requis : post_id, author, content, full_text, published_date, source, keyword.

**Validates: Requirements 1.2, 2.2, 3.2, 3.3**

### Property 3: Limitation du nombre de résultats

*Pour toute* opération de scraping avec un paramètre max_results, le nombre de posts retournés ne doit jamais dépasser cette limite, quelle que soit la quantité de données disponibles.

**Validates: Requirements 1.4**

### Property 4: Nettoyage du texte Facebook

*Pour tout* texte brut extrait de Facebook, le texte nettoyé ne doit contenir ni répétitions de "Facebook", ni lettres isolées verticales, ni bruits d'interface courants (J'aime, Commenter, Partager, etc.).

**Validates: Requirements 2.4**

### Property 5: Détection des doublons en session

*Pour toute* session de scraping, si un post avec le même contenu (basé sur un hash) est rencontré plusieurs fois, il ne doit apparaître qu'une seule fois dans les résultats finaux.

**Validates: Requirements 2.5**

### Property 6: Contrainte d'unicité post_id + source

*Pour tout* couple (post_id, source), il ne peut exister qu'un seul enregistrement dans la base de données. Toute tentative d'insertion d'un doublon doit être ignorée ou échouer.

**Validates: Requirements 3.4, 4.1**

### Property 7: Génération automatique des timestamps

*Pour tout* post créé, les champs created_at et updated_at doivent être automatiquement générés avec la date/heure actuelle au moment de la création.

**Validates: Requirements 3.5**

### Property 8: Mise à jour du timestamp sur doublon

*Pour tout* post existant détecté lors d'une tentative d'insertion, seul le champ updated_at doit être modifié, tous les autres champs doivent rester inchangés.

**Validates: Requirements 4.4**

### Property 9: Structure de réponse de scraping

*Pour toute* réponse de scraping réussie (Twitter ou Facebook), le JSON retourné doit contenir exactement ces champs : total_collected, new_posts, duplicates, posts (liste).

**Validates: Requirements 5.3, 6.3**

### Property 10: Validation du keyword non vide

*Pour toute* requête de scraping, si le keyword est vide ou composé uniquement d'espaces, le système doit rejeter la requête avec une erreur de validation avant d'appeler l'API externe.

**Validates: Requirements 5.5**

### Property 11: Acceptation des paramètres API

*Pour tout* endpoint de scraping (Twitter ou Facebook), le système doit accepter un paramètre keyword (requis) et un paramètre max_results (optionnel avec valeur par défaut).

**Validates: Requirements 5.2, 6.2**

### Property 12: Score de véracité dans l'intervalle valide

*Pour tout* post analysé par le AI_Verifier, le score de véracité retourné doit être un nombre flottant compris entre 0.0 et 1.0 inclus.

**Validates: Requirements 7.2**

### Property 13: Explication de véracité fournie

*Pour tout* post analysé par le AI_Verifier, une explication textuelle non vide doit être fournie avec le score de véracité.

**Validates: Requirements 7.3**

### Property 14: Persistance des données de véracité

*Pour tout* post vérifié par l'IA, les champs veracity_score, veracity_explanation et verified_at doivent être sauvegardés dans la base de données.

**Validates: Requirements 7.4**

### Property 15: Mise à jour des champs de véracité

*Pour tout* post existant soumis à vérification, après l'analyse IA, les champs veracity_score, veracity_explanation et verified_at doivent être mis à jour avec les nouvelles valeurs.

**Validates: Requirements 8.3, 8.5**

### Property 16: Filtrage des posts

*Pour toute* requête GET /api/osint/posts/ avec des filtres (source, keyword, date_from, date_to, min_veracity_score), seuls les posts correspondant à tous les critères fournis doivent être retournés.

**Validates: Requirements 9.2**

### Property 17: Pagination fonctionnelle

*Pour toute* requête GET /api/osint/posts/ avec les paramètres page et page_size, le système doit retourner exactement page_size résultats (ou moins si c'est la dernière page) et les métadonnées de pagination appropriées.

**Validates: Requirements 9.3**

### Property 18: Tri par défaut décroissant

*Pour toute* requête GET /api/osint/posts/ sans paramètre de tri explicite, les résultats doivent être triés par published_date en ordre décroissant (plus récent en premier).

**Validates: Requirements 9.5**

### Property 19: Logging des requêtes de scraping

*Pour toute* requête de scraping (Twitter ou Facebook), un log doit être créé contenant au minimum : timestamp, keyword, source, et nombre de résultats collectés.

**Validates: Requirements 11.1**

### Property 20: Non-exposition des credentials

*Pour toute* réponse API et tout log généré, aucun credential (bearer token, password, API key) ne doit apparaître en clair dans le contenu.

**Validates: Requirements 12.2**

### Property 21: Vérification de l'authentification

*Pour toute* requête vers un endpoint protégé, le système doit vérifier la présence et la validité d'un token d'authentification avant d'exécuter la logique métier.

**Validates: Requirements 12.3**



## Error Handling

### Stratégie générale

Le système utilise une approche structurée pour la gestion des erreurs avec des codes HTTP appropriés et des messages d'erreur détaillés.

### Types d'erreurs

#### 1. Erreurs de validation (HTTP 400)

```python
{
    "error": "validation_error",
    "message": "Le keyword ne peut pas être vide",
    "field": "keyword"
}
```

**Cas d'usage:**
- Keyword vide ou invalide
- max_results hors limites (< 1 ou > 500)
- Paramètres manquants

#### 2. Erreurs d'authentification (HTTP 401)

```python
{
    "error": "authentication_required",
    "message": "Token d'authentification manquant ou invalide"
}
```

**Cas d'usage:**
- Token manquant
- Token expiré
- Token invalide

#### 3. Erreurs de ressource non trouvée (HTTP 404)

```python
{
    "error": "not_found",
    "message": "Post avec l'ID 12345 introuvable",
    "resource": "post",
    "resource_id": "12345"
}
```

**Cas d'usage:**
- Post inexistant lors de la vérification IA
- Endpoint inexistant

#### 4. Erreurs de rate limiting (HTTP 429)

```python
{
    "error": "rate_limit_exceeded",
    "message": "Limite de requêtes atteinte. Réessayez dans 15 minutes",
    "retry_after": 900,
    "source": "twitter_api"
}
```

**Cas d'usage:**
- Rate limit Twitter API
- Rate limit interne de l'application

#### 5. Erreurs serveur (HTTP 500)

```python
{
    "error": "internal_server_error",
    "message": "Erreur lors du scraping Facebook",
    "details": "Connection timeout after 60s",
    "trace_id": "abc-123-def"
}
```

**Cas d'usage:**
- Erreurs de scraping (timeout, connexion)
- Erreurs de base de données
- Erreurs du modèle IA

### Gestion des erreurs par composant

#### TwitterScraperService

```python
try:
    tweets = self.client.search_recent_tweets(query=query, max_results=max_results)
except tweepy.TooManyRequests as e:
    raise RateLimitError(
        message="Twitter API rate limit exceeded",
        retry_after=900,
        source="twitter_api"
    )
except tweepy.TwitterServerError as e:
    raise ExternalAPIError(
        message="Twitter API server error",
        status_code=e.response.status_code,
        details=str(e)
    )
```

#### FacebookScraperService

```python
try:
    page.goto(SEARCH_URL, wait_until="domcontentloaded", timeout=60000)
except TimeoutError:
    raise ScrapingError(
        message="Facebook page load timeout",
        source="facebook",
        details="Page did not load within 60 seconds"
    )
except Exception as e:
    raise ScrapingError(
        message="Facebook scraping failed",
        source="facebook",
        details=str(e)
    )
```

#### AIVerificationService

```python
try:
    score, explanation = self.model.predict(content)
except Exception as e:
    logger.error(f"AI verification failed: {e}", exc_info=True)
    # Retourner des valeurs par défaut plutôt que de faire échouer
    return (None, "Verification failed: model error")
```

### Logging des erreurs

Toutes les erreurs sont loggées avec :
- Timestamp
- Niveau (ERROR, WARNING)
- Message d'erreur
- Stack trace (pour les erreurs inattendues)
- Contexte (keyword, source, user_id)
- Trace ID pour le suivi

```python
logger.error(
    "Scraping failed",
    extra={
        "trace_id": trace_id,
        "keyword": keyword,
        "source": "twitter",
        "user_id": request.user.id,
        "error_type": type(e).__name__
    },
    exc_info=True
)
```

## Testing Strategy

### Approche de test duale

Le système utilise deux approches complémentaires pour assurer la correctness :

1. **Tests unitaires** : Vérifient des exemples spécifiques, des cas limites et des conditions d'erreur
2. **Tests basés sur les propriétés** : Vérifient les propriétés universelles sur de nombreuses entrées générées

### Tests unitaires

#### Couverture des tests unitaires

**Models (SocialPost)**
- Création d'un post avec tous les champs
- Contrainte d'unicité (post_id, source)
- Génération automatique des timestamps
- Validation des choix de source (twitter/facebook)

**Serializers**
- Sérialisation complète d'un post
- Validation des champs requis
- Validation des limites (max_results)
- Gestion des champs optionnels

**Services**
- TwitterScraperService : parsing d'un tweet
- FacebookScraperService : nettoyage de texte
- DuplicateCheckService : détection de doublons
- AIVerificationService : score dans l'intervalle valide

**Views**
- Endpoints accessibles avec authentification
- Rejet des requêtes non authentifiées
- Validation des paramètres
- Codes HTTP appropriés

**Cas limites**
- Keyword vide
- max_results = 0 ou négatif
- Post inexistant pour vérification
- Texte Facebook avec caractères spéciaux

### Tests basés sur les propriétés (Property-Based Testing)

#### Configuration

- **Framework** : Hypothesis (Python)
- **Itérations minimales** : 100 par test
- **Stratégies de génération** : Générateurs personnalisés pour posts, keywords, dates

#### Propriétés à tester

Chaque propriété du design document doit avoir un test correspondant :

**Property 1 : Scraping recherche le mot-clé**
```python
@given(keyword=st.text(min_size=1, max_size=255))
@settings(max_examples=100)
def test_scraping_searches_keyword(keyword):
    """Feature: osint-social-media-api, Property 1: Scraping recherche le mot-clé fourni"""
    # Test que le système tente de rechercher le keyword
    pass
```

**Property 2 : Extraction complète des champs**
```python
@given(post_data=st.builds(generate_tweet_data))
@settings(max_examples=100)
def test_complete_field_extraction(post_data):
    """Feature: osint-social-media-api, Property 2: Extraction complète des champs requis"""
    # Test que tous les champs requis sont extraits
    pass
```

**Property 3 : Limitation du nombre de résultats**
```python
@given(max_results=st.integers(min_value=1, max_value=500))
@settings(max_examples=100)
def test_result_limit_respected(max_results):
    """Feature: osint-social-media-api, Property 3: Limitation du nombre de résultats"""
    # Test que le nombre de résultats ne dépasse jamais max_results
    pass
```

**Property 4 : Nettoyage du texte Facebook**
```python
@given(raw_text=st.text(min_size=10))
@settings(max_examples=100)
def test_facebook_text_cleaning(raw_text):
    """Feature: osint-social-media-api, Property 4: Nettoyage du texte Facebook"""
    cleaned = FacebookScraperService().clean_text(raw_text)
    # Vérifier absence de répétitions, bruits, etc.
    assert "Facebook" * 2 not in cleaned
    assert not re.search(r'(?m)^[a-zA-Z]\s*$', cleaned)
```

**Property 6 : Contrainte d'unicité**
```python
@given(post_id=st.text(min_size=1), source=st.sampled_from(['twitter', 'facebook']))
@settings(max_examples=100)
def test_unique_constraint(post_id, source):
    """Feature: osint-social-media-api, Property 6: Contrainte d'unicité post_id + source"""
    # Créer un post
    post1 = SocialPost.objects.create(post_id=post_id, source=source, ...)
    # Tenter de créer un doublon doit échouer
    with pytest.raises(IntegrityError):
        SocialPost.objects.create(post_id=post_id, source=source, ...)
```

**Property 10 : Validation du keyword**
```python
@given(keyword=st.text(max_size=0) | st.just("   "))
@settings(max_examples=100)
def test_empty_keyword_rejected(keyword):
    """Feature: osint-social-media-api, Property 10: Validation du keyword non vide"""
    serializer = ScrapingRequestSerializer(data={"keyword": keyword})
    assert not serializer.is_valid()
    assert "keyword" in serializer.errors
```

**Property 12 : Score de véracité valide**
```python
@given(content=st.text(min_size=10))
@settings(max_examples=100)
def test_veracity_score_range(content):
    """Feature: osint-social-media-api, Property 12: Score de véracité dans l'intervalle valide"""
    score, explanation = AIVerificationService().verify_post(content)
    assert 0.0 <= score <= 1.0
```

**Property 16 : Filtrage des posts**
```python
@given(
    source=st.sampled_from(['twitter', 'facebook']),
    keyword=st.text(min_size=1, max_size=50)
)
@settings(max_examples=100)
def test_post_filtering(source, keyword):
    """Feature: osint-social-media-api, Property 16: Filtrage des posts"""
    # Créer des posts avec différentes sources et keywords
    # Filtrer et vérifier que seuls les posts correspondants sont retournés
    pass
```

**Property 20 : Non-exposition des credentials**
```python
@given(endpoint=st.sampled_from(['/api/osint/scrape/twitter/', '/api/osint/posts/']))
@settings(max_examples=100)
def test_no_credential_exposure(endpoint):
    """Feature: osint-social-media-api, Property 20: Non-exposition des credentials"""
    response = client.get(endpoint)
    response_text = response.content.decode()
    # Vérifier qu'aucun credential n'apparaît
    assert settings.TWITTER_BEARER_TOKEN not in response_text
    assert settings.FACEBOOK_PASSWORD not in response_text
```

#### Générateurs personnalisés

```python
@st.composite
def generate_tweet_data(draw):
    """Génère des données de tweet aléatoires"""
    return {
        'id': draw(st.integers(min_value=1)),
        'text': draw(st.text(min_size=1, max_size=280)),
        'author': draw(st.text(min_size=1, max_size=50)),
        'created_at': draw(st.datetimes())
    }

@st.composite
def generate_facebook_post_data(draw):
    """Génère des données de post Facebook aléatoires"""
    return {
        'author': draw(st.text(min_size=1, max_size=100)),
        'author_url': draw(st.from_regex(r'https://facebook\.com/[\w\-]+', fullmatch=True)),
        'text': draw(st.text(min_size=50, max_size=1000)),
        'date': draw(st.text(min_size=1, max_size=50))
    }
```

### Tests d'intégration

**Scénarios de bout en bout**
1. Scraping Twitter → Sauvegarde → Vérification IA → Consultation
2. Scraping Facebook → Détection doublon → Mise à jour timestamp
3. Filtrage et pagination avec gros volume de données

**Tests de performance**
- Insertion de 10,000 posts avec bulk_create
- Requête avec filtres sur 100,000 posts
- Scraping concurrent de multiple keywords

### Exécution des tests

```bash
# Tests unitaires
pytest tests/unit/ -v

# Tests de propriétés
pytest tests/properties/
