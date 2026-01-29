# Design Document - OSINT API Conversion

## Overview

Ce document décrit l'architecture et la conception détaillée pour la conversion des scripts OSINT (Twitter et Facebook) en APIs REST Django. Le système utilisera Django REST Framework pour les endpoints, Celery pour le traitement asynchrone, et Playwright/Tweepy pour le scraping. L'architecture privilégie la modularité, la performance et la sécurité.

## Architecture

### High-Level Architecture

```
┌─────────────────┐
│   API Client    │
└────────┬────────┘
         │ HTTP REST
         ▼
┌─────────────────────────────────────┐
│      Django REST Framework          │
│  ┌──────────────────────────────┐  │
│  │   URL Router & Views         │  │
│  └──────────┬───────────────────┘  │
│             │                       │
│  ┌──────────▼───────────────────┐  │
│  │   Serializers & Validation   │  │
│  └──────────┬───────────────────┘  │
└─────────────┼───────────────────────┘
              │
    ┌─────────┴─────────┐
    │                   │
    ▼                   ▼
┌───────────┐    ┌──────────────┐
│  Celery   │    │   Database   │
│  Workers  │    │  (Postgres)  │
└─────┬─────┘    └──────────────┘
      │
      ├──────────┬──────────────┐
      │      │              │
      ▼          ▼              ▼
┌──────────┐ ┌────────────┐ ┌─────────┐
│ Twitter  │ │ Facebook   │ │ Result  │
│ Scraper  │ │ Scraper    │ │ Storage │
└────┬─────┘ └─────┬──────┘ └─────────┘
     │             │
     ▼             ▼
┌──────────┐ ┌────────────┐
│ Tweepy   │ │ Playwright │
│   API    │ │  Browser   │
└──────────┘ └────────────┘
```

### Component Responsibilities

- **API Layer**: Gère les requêtes HTTP, validation, authentification
- **Task Queue**: Celery pour traitement asynchrone des scraping tasks
- **Scraper Modules**: Logique métier pour Twitter et Facebook
- **Data Layer**: Models Django pour persistance
- **External Services**: Tweepy API et Playwright pour scraping

## Components and Interfaces

### 1. Data Models (models.py)

#### ScrapingTask Model
```python
class ScrapingTask(models.Model):
    task_id = models.CharField(max_length=255, unique=True, db_index=True)
    task_type = models.CharField(max_length=50)  # 'twitter' or 'facebook'
    status = models.CharField(max_length=20)  # 'pending', 'processing', 'completed', 'failed'
    parameters = models.JSONField()  # Store search parameters
    result_count = models.IntegerField(default=0)
    error_message = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    completed_at = models.DateTimeField(null=True, blank=True)
```

#### TwitterPost Model
```python
class TwitterPost(models.Model):
    task = models.ForeignKey(ScrapingTask, on_delete=models.CASCADE, related_name='twitter_posts')
    tweet_id = models.CharField(max_length=100, unique=True, db_index=True)
    author = models.CharField(max_length=255)
    text = models.TextField()
    created_at = models.DateTimeField()
    scraped_at = models.DateTimeField(auto_now_add=True)
    search_query = models.CharField(max_length=500, db_index=True)
    metadata = models.JSONField(default=dict)  # For extensibility
```

#### FacebookPost Model
```python
class FacebookPost(models.Model):
    task = models.ForeignKey(ScrapingTask, on_delete=models.CASCADE, related_name='facebook_posts')
    author = models.CharField(max_length=255)
    author_url = models.URLField(null=True, blank=True)
    date = models.CharField(max_length=100)# Facebook dates are relative
    text = models.TextField()
    full_text = models.TextField()
    scraped_at = models.DateTimeField(auto_now_add=True)
    keyword = models.CharField(max_length=500, db_index=True)
    scroll_number = models.IntegerField()
    source_method = models.CharField(max_length=50)  # 'feed_container' or 'heuristic'
    text_hash = models.CharField(max_length=64, db_index=True)  # For duplicate detection
```

### 2. Serializers (serialisers.py)

#### Input Serializers
```python
class
 serializers.IntegerField(default=4, min_value=1, max_value=10)
    max_posts = serializers.IntegerField(default=30, min_value=1, max_value=100)

    def validate_keyword(self, value):
        if not value.strip():
            raise serializers.ValidationError("Keyword cannot be empty")
        return value.strip()
```

#### Output Serializers
```python
class ScrapingTaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = ScrapingTask
        fields = ['task_id', 'task_type', 'status', 'parameters',
                  'result_count', 'error_message', 'created_at', 'completed_at']
        read_only_fields = ['task_id', 'created_at', 'completed_at']

class TwitterPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = TwitterPost
        fields = ['id', 'tweet_id', 'author', 'text', 'created_at',
                  'scraped_at', 'search_query']
        read_only_fields = fields

class FacebookPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = FacebookPost
        fields = ['id', 'author', 'author_url', 'date', 'text',
                  'full_text', 'scraped_at', 'keyword', 'scroll_number', 'source_method']
        read_only_fields = fields
```

### 3. Views (views.py)

#### TwitterSearchView
```python
class TwitterSearchView(APIView):
    permission_classes = [IsAuthenticated]
    throttle_classes = [UserRateThrottle]

    def post(self, request):
        serializer = TwitterSearchSerializer(data=request.data)
        if serializer.is_valid():
            task = scrape_twitter_async.delay(
                query=serializer.validated_data['query'],
                max_results=serializer.validated_data['max_results']
            )
            scraping_task = ScrapingTask.objects.create(
                task_id=task.id,
                task_type='twitter',
                status='pending',
                parameters=serializer.validated_data
            )
            return Response(
                ScrapingTaskSerializer(scraping_task).data,
                status=status.HTTP_202_ACCEPTED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
```

#### FacebookSearchView
```python
class FacebookSearchView(APIView):
    permission_classes = [IsAuthenticated]
    throttle_classes = [UserRateThrottle]

    def post(self, request):
        serializer = FacebookSearchSerializer(data=request.data)
        if serializer.is_valid():
   task = scrape_facebook_async.delay(
                keyword=serializer.validated_data['keyword'],
                scroll_depth=serializer.validated_data['scroll_depth'],
                max_posts=serializer.validated_data['max_posts']
            )
            scraping_task = ScrapingTask.objects.create(
                task_id=task.id,
                task_type='facebook',
                status='pending',
                parameters=serializer.validated_data
            )
            return Response(
NotExist:
            return Response(
                {'error': 'Task not found'},
                status=status.HTTP_404_NOT_FOUND
            )
```

#### TaskResultsView
```python
class TaskResultsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, task_id):
        try:
            task = ScrapingTask.objects.get(task_id=task_id)
            if task.task_type == 'twitter':
                posts = task.twitter_posts.all()
                serializer = TwitterPostSeriali
 Tasks (tasks.py)

#### Twitter Scraping Task
```python
@shared_task(bind=True, max_retries=3)
def scrape_twitter_async(self, query, max_results=100):
    task_id = self.request.id
    task = ScrapingTask.objects.get(task_id=task_id)

    try:
        task.status = 'processing'
               tweet_id=str(tweet.id),
                author=str(tweet.author_id),
                text=tweet.text,
                created_at=tweet.created_at,
                search_query=query
            ))

        TwitterPost.objects.bulk_create(posts_to_create, ignore_conflicts=True)

        task.status = 'completed'
        task.result_count = len(posts_to_create)
        task.completed_at = timezone.now()
        task.save()

        return {'status': 'completed', 'count': len(posts_to_create)}

    except tweepy.TooManyRequests as e:
        task.status = 'failed'
        task.error_message = 'Twitter API ra
)

        # Run Facebook scraper
        results = run_facebook_scraper(keyword, scroll_depth, max_post
               text_hash=result['text_hash']
            ))

        FacebookPost.objects.bulk_create(posts_to_create, ignore_conflicts=True)

        task.status = 'completed'
        task.result_count = len(posts_to_create)
        task.completed_at = timezone.now()
        task.save()

        return {'status': 'completed', 'count': len(posts_to_create)}

    except Exception as e:
        task.status = 'failed'
        task.error_message = str(e)
        task.save()
        raise
```

### 5. Scraper Utilities

#### Twitter Scraper (utils/twitter_scraper.py)
```python
class TwitterScraper:
    def __init__(self, bearer_token):
        self.cl
 except Exception as e:
            logger.error(f"Twitter scraping error: {e}")
            raise
```

#### Facebook Scraper (utils/facebook_scraper.py)
```python
class FacebookScraper:
    def __init__(self, email, password, session_dir):
        self.email = email
        self.password = password
        self.session_dir = session_dir
        self.seen_hashes = set()

    def clean_text(self, text):
        # Remove Facebook UI noise
        text = re.sub(r'(Facebook\s*){2,}', '', text, flags=re.IGNORECASE)
        text = re.sub(r'(?m)^[a-zA-Z\s]\s*$', '', text)

        noise_patterns = [
            r"Commenter en tant que .*",
            r"\d+ discussions no

        with sync_playwright() as p:
            browser = p.chromium.launch_persistent_context(
                self.session_dir,
                headless=False,
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
                viewport={"width": 1280, "height": 720},
                slow_mo=100
            )

            page = browser.new_page()
            page.goto(search_url, wait_until="domcontentloaded")
            time.sleep(5)

            # Handle authentication
            if page.query_selector("input[name='email']"):
                self._authenticate(page)

            # Scrape posts
   for scroll_num in range(scroll_depth):
                self._scroll_page(page, scroll_num)
                posts = self._extract_posts(page, keyword, scroll_num)
                results.extend(posts)

                if len(results) >= max_posts:
                    break

            browser.close()

        return results[:max_posts]

    def _authenticate(self, page):
        # Authentication logic
        pass

    def _scroll_page(self, page, scroll_num):
   json parameters
        int result_count
        text error_message
        datetime created_at
        datetime completed_at
    }

    TwitterPost {
        int id PK
        string task_id FK
        string tweet_id
        string author
        text text
        datetime created_at
        datetime scraped_at
        string search_query
        json metadata
    }

    FacebookPost {
        int id PK
        string task_id FK
        string author
        string author_url
        string date
        text text
        text full_text
        datetime scraped_at
        string keyword
        int scroll_number
        string source_method
        string text_hash
    }
```

### Indexes
- `ScrapingTask.task_id` (unique)
- `ScrapingTask.created_at`
- `TwitterPost.tweet_id` (unique)
- `TwitterPost.search_query`
- `FacebookPost.keyword`
- `FacebookPost.text_hash`



## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system—essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*

### API Request/Response Properties

**Property 1: Twitter search query validation**
*For any* Twitter search request, if the query is empty or contains only whitespace, the system should reject it with HTTP 400 and a validation error message.
**Validates: Requirements 1.6**

**Property 2: Twitter API response structure**
*For any* successful Twitter search request, the response should contain tweet_id, text, author information, and created_at fields for each tweet.
**Validates: Requirements 1.7**

**Property 3: Twitter max_results parameter validation**
*For any* Twitter search request, if max_results is provided, it should be between 1 and 100 inclusive; values outside this range should be rejected with HTTP 400.
**Validates: Requirements 1.4**

**Property 4: Facebook keyword validation**
*For any* Facebook search request, if the keyword is empty or contains only whitespace, the system should reject it with HTTP 400 and a validation error message.
**Validates: Requirements 2.1**

**Property 5: Facebook post structure**
*For any* successfully extracted Facebook post, the data should contain author, author_url, date, text, full_text, keyword, scroll_number, and source_method fields.
**Validates: Requirements 2.4, 2.7**

**Property 6: Facebook text cleaning**
*For any* extracted Facebook post text, the cleaning function should remove UI noise patterns (Facebook repetitions, interface buttons, isolated letters) and return only meaningful content lines.
**Validates: Requirements 2.3**

**Property 7: Duplicate post detection**
*For any* set of Facebook posts with identical text hashes, only one post should be stored in the database.
**Validates: Requirements 2.5**

**Property 8: Facebook scroll depth configuration**
*For any* Facebook search request with a scroll_depth parameter, the scraper should perform exactly that number of scroll iterations (within the valid range of 1-10).
**Validates: Requirements 2.6**

### Asynchronous Task Properties

**Property 9: Async task creation**
*For any* scraping request (Twitter or Facebook), the system should immediately create a ScrapingTask record and return HTTP 202 with a task_id.
**Validates: Requirements 3.1, 3.3**

**Property 10: Task status values**
*For any* task status query, the returned status should be one of: 'pending', 'processing', 'completed', or 'failed'.
**Validates: Requirements 3.5**

**Property 11: Task completion persistence**
*For any* successfully completed scraping task, the results should be stored in the database and the task's result_count should match the number of stored posts.
**Validates: Requirements 3.6**

**Property 12: Task failure error storage**
*For any* failed scraping task, the ScrapingTask record should contain a non-empty error_message field.
**Validates: Requirements 3.7**

### Data Validation Properties

**Property 13: Post data integrity**
*For any* post (Twitter or Facebook) being stored, all required fields should be non-null and within their defined length constraints before saving.
**Validates: Requirements 4.6**

**Property 14: Task record updates**
*For any* scraping task that transitions to 'completed' status, the completed_at timestamp should be set and result_count should be updated.
**Validates: Requirements 4.4**

**Property 15: Invalid input rejection**
*For any* API request with invalid data (missing required fields, wrong types, out-of-range values), the system should return HTTP 400 with detailed validation errors.
**Validates: Requirements 5.3**

**Property 16: Sensitive data exclusion**
*For any* serialized API response, the output should not contain credentials, bearer tokens, passwords, or internal database IDs.
**Validates: Requirements 5.5**

**Property 17: Twitter API limit validation**
*For any* Twitter search request, if max_results exceeds 100, the system should reject it with a validation error.
**Validates: Requirements 5.6**

### Error Handling Properties

**Property 18
