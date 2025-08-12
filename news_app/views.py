from django.shortcuts import render
from newsapi import NewsApiClient
import os

def index(request):
    # Initialize NewsAPI client
    newsapi = NewsApiClient(api_key=os.environ.get("NEWS_API_KEY"))

    # Fetch top headlines (example: Nigeria, general news)
    headlines = newsapi.get_everything(
        q="nigeria",  # Nigeria (2-letter ISO code)
        #category="general",  # General news
        page_size=15,  # Limit to 10 articles
        #sources='bbc-news,the-verge',
    	language='en',
    	
    	)

    

    articles = headlines["articles"]

    # Prepare data for the template
    news_data = []
    for article in articles:
        news_data.append({
            "title": article.get("title", "No title"),
            "description": article.get("description", "No description"),
            "url": article.get("url", "#"),
            "image": article.get("urlToImage", "/static/default-image.jpg"),
            "published_at": article.get("publishedAt", "")
        })

    return render(request, "news_app/index.html", {"news_data": news_data})