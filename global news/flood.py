# flood.py - Module for fetching flood alerts
import feedparser  # Import the feedparser library to parse RSS feeds

def fetch_floods():  # Define a function to fetch flood alerts
    """
    Fetches flood alerts from ReliefWeb RSS feed.
    Note: ReliefWeb RSS feeds often do not provide explicit latitude/longitude coordinates in the standard fields.
    """
    url = "https://reliefweb.int/feeds/alerts.xml"  # Set the URL for the ReliefWeb RSS feed
    # Parse the feed using a custom User-Agent to prevent being blocked by the server
    feed = feedparser.parse(url, agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36')
    events = []  # Initialize an empty list to store the filtered flood events

    for entry in feed.entries:  # Iterate through each entry in the parsed feed
        # Check if the word "flood" is present in the entry title (converted to lowercase for case-insensitivity)
        if "flood" in entry.title.lower():
            events.append({  # Append a dictionary representing the flood event to the events list
                'type': 'Flood',  # Set the event type to 'Flood'
                'id': entry.id,  # Store the unique ID of the entry
                'place': entry.title,  # Use the title as the place description (specific location fields are often missing)
                'time': entry.published,  # Store the publication time of the alert
                'latitude': None,  # Set latitude to None as it is not reliably available in the RSS feed
                'longitude': None,  # Set longitude to None (these events won't be plotted on the map)
                'description': entry.title  # Use the title as the description
            })
    return events  # Return the list of collected flood events
