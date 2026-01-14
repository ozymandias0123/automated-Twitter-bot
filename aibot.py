import tweepy
import time
from datetime import datetime
from openai import OpenAI, RateLimitError
import os
import logging
import json
from pathlib import Path
from dotenv import load_dotenv
import random

load_dotenv()
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

BEARER_TOKEN = os.getenv("TWITTER_BEARER_TOKEN")
API_KEY = os.getenv("TWITTER_API_KEY")
API_SECRET_KEY = os.getenv("TWITTER_API_SECRET_KEY")
ACCESS_TOKEN = os.getenv("TWITTER_ACCESS_TOKEN")
ACCESS_TOKEN_SECRET = os.getenv("TWITTER_ACCESS_TOKEN_SECRET")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

required = {
    "TWITTER_BEARER_TOKEN": BEARER_TOKEN,
    "TWITTER_API_KEY": API_KEY,
    "TWITTER_API_SECRET_KEY": API_SECRET_KEY,
    "TWITTER_ACCESS_TOKEN": ACCESS_TOKEN,
    "TWITTER_ACCESS_TOKEN_SECRET": ACCESS_TOKEN_SECRET,
    "OPENAI_API_KEY": OPENAI_API_KEY
}
for name, value in required.items():
    if not value:
        raise ValueError(f"{name} not found in environment variables.")

openai_client = OpenAI(api_key=OPENAI_API_KEY)
auth = tweepy.OAuth1UserHandler(API_KEY, API_SECRET_KEY, ACCESS_TOKEN, ACCESS_TOKEN_SECRET)
api = tweepy.API(auth)
client = tweepy.Client(
    bearer_token=BEARER_TOKEN,
    consumer_key=API_KEY,
    consumer_secret=API_SECRET_KEY,
    access_token=ACCESS_TOKEN,
    access_token_secret=ACCESS_TOKEN_SECRET,
    wait_on_rate_limit=True
)

CACHE_FILE = Path("tweet_cache.json")

def load_cached_tweets():
    if CACHE_FILE.exists():
        with open(CACHE_FILE, "r") as f:
            return json.load(f)
    return []

def save_cached_tweets(tweets):
    with open(CACHE_FILE, "w") as f:
        json.dump(tweets, f)

def generate_crypto_message(max_retries=5):
    cached_tweets = load_cached_tweets()
    if cached_tweets:
        tweet = cached_tweets.pop(0)
        save_cached_tweets(cached_tweets)
        return tweet

    for attempt in range(max_retries):
        try:
            response = openai_client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "Crypto writer."},
                    {"role": "user", "content": "Generate 10 creative tweets about crypto (each max 280 chars):"}
                ],
                max_tokens=500,
                temperature=0.8
            )
            tweets = response.choices[0].message.content.strip().split("\n")
            tweets = [t.strip() for t in tweets if t.strip() and len(t.strip()) <= 280][:10]
            if not tweets:
                return "Crypto rocks! #Blockchain"
            save_cached_tweets(tweets[1:])
            logger.info(f"Tokens used: {response.usage.total_tokens}")
            return tweets[0]
        except RateLimitError as e:
            if attempt == max_retries - 1:
                logger.error(f"Max retries reached: {e}")
                return "Crypto rocks! #Blockchain"
            wait_time = min(60, (2 ** attempt) + (random.random() * 0.5))
            logger.info(f"Rate limit hit, waiting {wait_time:.2f} seconds...")
            time.sleep(wait_time)
        except Exception as e:
            logger.error(f"Error generating batch: {e}")
            return "Crypto rocks! #Blockchain"

def post_text_tweet(message):
    try:
        response = client.create_tweet(text=message)
        logger.info(f"Tweet posted: {message}")
        return response
    except Exception as e:
        logger.error(f"Error posting tweet: {e}")
        return None

def main():
    try:
        while True:
            tweet_message = generate_crypto_message()
            if not tweet_message:
                logger.warning("No message generated. Skipping.")
                time.sleep(3600)
                continue

            response = post_text_tweet(tweet_message)
            if response:
                logger.info(f"Posted tweet at {datetime.now()}")
            else:
                logger.warning(f"Failed to post at {datetime.now()}")

            time.sleep(3600)
    except KeyboardInterrupt:
        logger.info("Shutting down.")
    except Exception as e:
        logger.error(f"Main loop error: {e}")

if __name__ == "__main__":
    main()

















