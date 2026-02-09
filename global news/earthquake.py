# earthquake.py - Module for fetching earthquake data
import requests  # Import the requests library to make HTTP requests
from datetime import datetime  # Import the datetime class to handle date and time conversions

# Define a dictionary for Nepal's geographical bounds (not currently used in global fetch but useful for filtering)
NEPAL_BOUNDS = {
    "min_lat": 26.347,  # Minimum latitude for Nepal
    "max_lat": 30.447,  # Maximum latitude for Nepal
    "min_lon": 80.058,  # Minimum longitude for Nepal
    "max_lon": 88.201   # Maximum longitude for Nepal
}

def fetch_earthquakes():  # Define a function to fetch earthquake data
    url = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_hour.geojson"  # Set the URL for the USGS Earthquake Feed (past hour)
    response = requests.get(url)  # Send a GET request to the URL
    data = response.json()  # Parse the JSON response into a Python dictionary
    events = []  # Initialize an empty list to store the processed earthquake events

    for feature in data['features']:  # Iterate through each feature (earthquake) in the data
        lon, lat, depth = feature['geometry']['coordinates']  # Extract longitude, latitude, and depth from the geometry coordinates
        prop = feature['properties']  # Extract the properties dictionary for the event
        # Global fetch - no bounds check is performed here
        events.append({  # Append a dictionary representing the earthquake event to the events list
            'type': 'Earthquake',  # Set the event type to 'Earthquake'
            'id': feature['id'],  # Store the unique ID of the feature
            'place': prop['place'],  # Store the place description
            'time': datetime.utcfromtimestamp(prop['time'] / 1000).strftime('%Y-%m-%d %H:%M:%S'),  # Convert timestamp to readable string
            'latitude': lat,  # Store the latitude
            'longitude': lon,  # Store the longitude
            'magnitude': prop['mag'],  # Store the magnitude of the earthquake
            'depth': depth  # Store the depth of the earthquake
        })
    return events  # Return the list of collected earthquake events
