import os
import requests
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key= os.getenv("GROQ_API_KEY")
news_api=os.getenv("NEWS_API_KEY")
if not my_api_key:
    raise ValueError("key not avalable")
clint = Groq(api_key=my_api_key)
model="qwen/qwen3.8-27b"

def get_news(country,date,context):
    news_api=os.getenv("NEWS_API_KEY")
    url = "https://newsapi.org/v2/top-headlines"
    parasm = {
       "country" : country,
       "apikey" : news_api,
       "q": context,
        "from": date,
        "to": date,
        "language": "en"
    }
    print(parasm)
    response = requests.get(url, params=parasm)
    data = response.json()
    return data
print(get_news("in","2026-12-29","about the gold price"))
print("API key loaded:", bool(news_api))
