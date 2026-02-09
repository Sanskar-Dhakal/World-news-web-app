# market.py - Module for fetching share market and IPO news
import feedparser

def fetch_share_market_news():
    """
    Fetches general share market and IPO news from global sources.
    """
    rss_feeds = {
        "Yahoo Finance": "https://finance.yahoo.com/news/rssindex",
        "CNBC Market": "https://www.cnbc.com/id/10000664/device/rss/rss.html",
        "Investing.com": "https://www.investing.com/rss/news_25.rss",  # IPO News
        "MarketWatch": "http://feeds.marketwatch.com/marketwatch/marketpulse"
    }

    all_news = []

    for source, url in rss_feeds.items():
        try:
            feed = feedparser.parse(url, agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36')
            if not feed.entries:
                continue
            for entry in feed.entries[:3]:  # Top 3 from each
                all_news.append({
                    "source": source,
                    "title": entry.title,
                    "link": entry.link,
                    "published": entry.published if 'published' in entry else 'N/A'
                })
        except Exception as e:
            print(f"Error fetching {source}: {e}")
            continue
    return all_news

def fetch_country_share_market_news(country_name):
    """
    Fetches share market and IPO news for a specific country using Google News RSS.
    """
    # Query specifically for IPO and Share Market to capture "which share is going to be open"
    encoded_query = f"{country_name} IPO share market".replace(" ", "+")
    url = f"https://news.google.com/rss/search?q={encoded_query}+when:7d&hl=en-US&gl=US&ceid=US:en"
    
    feed = feedparser.parse(url, agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36')
    news_items = []
    
    if feed.entries:
        for entry in feed.entries[:5]:
            news_items.append({
                "source": entry.source.title if hasattr(entry, 'source') else "Google News",
                "title": entry.title,
                "link": entry.link,
                "published": entry.published if 'published' in entry else 'N/A'
            })
            
    return news_items
