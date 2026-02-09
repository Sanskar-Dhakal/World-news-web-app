# news.py - Module for fetching general news
import feedparser  # Import the feedparser library to parse RSS feeds

def fetch_news():  # Define a function to fetch general global news
    rss_feeds = {  # Define a dictionary of RSS feed sources and their URLs
        "BBC World": "http://feeds.bbci.co.uk/news/world/rss.xml",  # BBC World News RSS URL
        "CNN Top Stories": "http://rss.cnn.com/rss/edition.rss",  # CNN Top Stories RSS URL
        "Al Jazeera": "https://www.aljazeera.com/xml/rss/all.xml",  # Al Jazeera RSS URL
        "Reuters World": "https://www.reutersagency.com/feed/?best-topics=world-at-work&post_type=best",  # Reuters World RSS URL
        "The Kathmandu Post": "https://kathmandupost.com/rss", # Local source: The Kathmandu Post RSS URL
    }

    all_news = []  # Initialize an empty list to store all news items

    for source, url in rss_feeds.items():  # Iterate through each source and URL in the dictionary
        # Parse the feed using a custom User-Agent to avoid blocking
        feed = feedparser.parse(url, agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36')
        if not feed.entries:  # Check if the feed has no entries
            continue  # Skip to the next source if no entries are found
        for entry in feed.entries[:5]:  # Iterate through the top 5 entries from each source
            news = {  # Create a dictionary for the news item
                "source": source,  # Store the source name
                "title": entry.title,  # Store the news title
                "link": entry.link,  # Store the link to the full article
                "published": entry.published if 'published' in entry else 'N/A'  # Store the publication date or 'N/A'
            }
            all_news.append(news)  # Append the news item to the list

    return all_news  # Return the list of all collected news items

def fetch_country_news(country_name):  # Define a function to fetch news for a specific country
    encoded_country = country_name.replace(" ", "+")  # Replace spaces with plus signs for the URL query
    # Construct the Google News RSS search URL for the country, filtering for the last 7 days
    url = f"https://news.google.com/rss/search?q={encoded_country}+when:7d&hl=en-US&gl=US&ceid=US:en"
    
    # Parse the feed using a custom User-Agent
    feed = feedparser.parse(url, agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36')
    news_items = []  # Initialize an empty list for the country-specific news
    
    if feed.entries:  # Check if the feed has entries
        for entry in feed.entries[:10]: # Iterate through the top 10 entries
            news_items.append({  # Append a dictionary for the news item
                "source": entry.source.title if hasattr(entry, 'source') else "Google News",  # Store source title or default to Google News
                "title": entry.title,  # Store the news title
                "link": entry.link,  # Store the link
                "published": entry.published if 'published' in entry else 'N/A'  # Store the publication date
            })
            
    return news_items  # Return the list of country-specific news items
