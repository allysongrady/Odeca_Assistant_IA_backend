# import tweepy

# # Remplacez par votre Bearer Token
# client = tweepy.Client(bearer_token='AAAAAAAAAAAAAAAAAAAAAFsW6wEAAAAAJ9GU0dkC0tkFM1RjtaqCYN2SNaM%3DzycmzOYCJnSw7vUp30dgqYn2ULHfcSK1dbqP8lorNtRhdHZbey')

# # Recherche des tweets
# query = '"m23" -is:retweet'
# tweets = client.search_recent_tweets(query=query, max_results=10)

# for tweet in tweets.data:
#     print(f"Tweet: {tweet.text}\n")
    
_password="KALUBAndike2506"
_email="mushota09@gmail.com"
    
import tweepy

client = tweepy.Client(bearer_token='AAAAAAAAAAAAAAAAAAAAAFsW6wEAAAAAJ9GU0dkC0tkFM1RjtaqCYN2SNaM%3DzycmzOYCJnSw7vUp30dgqYn2ULHfcSK1dbqP8lorNtRhdHZbey')
query = '"m23" -is:retweet'

try:
    print("Recherche en cours...")
    tweets = client.search_recent_tweets(query=query, max_results=100)
    
    if tweets.data:
        for tweet in tweets.data:
            print(f"ID: {tweet.id} | Texte: {tweet.text}\n")
    else:
        print("Aucun tweet trouvé.")

except tweepy.TooManyRequests:
    print("Erreur 429 : Trop de requêtes ! Veuillez attendre 15 minutes avant de relancer.")
except Exception as e:
    print(f"Une erreur est survenue : {e}")
    