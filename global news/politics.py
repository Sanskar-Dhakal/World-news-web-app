# politics.py - Module for fetching political news
import feedparser  # Import the feedparser library to parse RSS feeds

def fetch_political_news():  # Define a function to fetch general political news
    rss_feeds = {  # Define a dictionary of political RSS feed sources
        "Politico": "https://www.politico.com/rss/politics08.xml",  # Politico RSS URL
        "BBC Politics": "http://feeds.bbci.co.uk/news/politics/rss.xml",  # BBC Politics RSS URL
        "CNN Politics": "http://rss.cnn.com/rss/cnn_allpolitics.rss",  # CNN Politics RSS URL
        "Kathmandu Post Politics": "https://kathmandupost.com/politics/rss"  # Kathmandu Post Politics RSS URL
    }

    all_news = []  # Initialize an empty list to store all political news

    for source, url in rss_feeds.items():  # Iterate through each source and URL
        try:  # Start a try block to handle potential errors during fetching
            # Parse the feed using a custom User-Agent
            feed = feedparser.parse(url, agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36')
            if not feed.entries:  # Check if the feed is empty
                continue  # Skip to the next source
            for entry in feed.entries[:5]:  # Iterate through the top 5 entries
                all_news.append({  # Append a dictionary for the news item
                    "source": source,  # Store the source name
                    "title": entry.title,  # Store the title
                    "link": entry.link,  # Store the link
                    "published": entry.published if 'published' in entry else 'N/A'  # Store the publication date
                })
        except Exception as e:  # Catch any exceptions that occur
            print(f"Error fetching {source}: {e}")  # Print an error message
            continue  # Continue to the next source
    return all_news  # Return the collected political news

def fetch_country_politics(country_name):  # Define a function to fetch political news for a specific country
    encoded_query = f"{country_name} politics".replace(" ", "+")  # Create a query string for "[Country] politics"
    # Construct the Google News RSS search URL
    url = f"https://news.google.com/rss/search?q={encoded_query}+when:7d&hl=en-US&gl=US&ceid=US:en"
    
    # Parse the feed using a custom User-Agent
    feed = feedparser.parse(url, agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36')
    news_items = []  # Initialize an empty list for the news items
    
    if feed.entries:  # Check if the feed has entries
        for entry in feed.entries[:5]:  # Iterate through the top 5 entries
            news_items.append({  # Append a dictionary for the news item
                "source": entry.source.title if hasattr(entry, 'source') else "Google News",  # Store source or default
                "title": entry.title,  # Store the title
                "link": entry.link,  # Store the link
                "published": entry.published if 'published' in entry else 'N/A'  # Store the publication date
            })
            
    return news_items  # Return the list of country-specific political news
