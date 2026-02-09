# landslide.py - Module for fetching landslide alerts
import feedparser  # Import the feedparser library to parse RSS feeds

def fetch_landslides():  # Define a function to fetch landslide alerts
    """
    Fetches landslide alerts from ReliefWeb RSS feed.
    Note: Similar to flood.py, this source often lacks explicit coordinates in the RSS feed.
    """
    url = "https://reliefweb.int/feeds/alerts.xml"  # Set the URL for the ReliefWeb RSS feed
    # Parse the feed using a custom User-Agent to prevent being blocked by the server
    feed = feedparser.parse(url, agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36')
    events = []  # Initialize an empty list to store the filtered landslide events

    for entry in feed.entries:  # Iterate through each entry in the parsed feed
        # Check if the word "landslide" is present in the entry title (converted to lowercase for case-insensitivity)
        if "landslide" in entry.title.lower():
            events.append({  # Append a dictionary representing the landslide event to the events list
                'type': 'Landslide',  # Set the event type to 'Landslide'
                'id': entry.id,  # Store the unique ID of the entry
                'place': entry.title,  # Use the title as the place description
                'time': entry.published,  # Store the publication time of the alert
                'latitude': None,  # Set latitude to None (coordinates are not available)
                'longitude': None,  # Set longitude to None (event won't be on the map)
                'description': entry.title  # Use the title as the description
            })
    return events  # Return the list of collected landslide events
