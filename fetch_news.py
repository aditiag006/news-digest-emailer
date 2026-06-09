import requests
from config_secrets import NEWS_API_KEY

def fetch_news(topic):
    api_key = NEWS_API_KEY
    url = "https://newsapi.org/v2/everything"
    params = {
        "q": topic,
        "apiKey": api_key,
        "pageSize": 5,
        "language": "en",
        "sortBy": "publishedAt"
    }
    response = requests.get(url, params=params)
    data = response.json()
    return data["articles"]
# Test it
articles = fetch_news("artificial intelligence")
for a in articles:
    print(a["title"], "-", a["source"]["name"])