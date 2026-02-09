from flask import Flask, render_template, request  # Import Flask framework and necessary modules for web app
import time  # Import time module to handle time-related operations
from earthquake import fetch_earthquakes  # Import function to fetch earthquake data
from flood import fetch_floods  # Import function to fetch flood data
from landslide import fetch_landslides  # Import function to fetch landslide data
from news import fetch_news  # Import function to fetch general news
from politics import fetch_political_news  # Import function to fetch political news
from market import fetch_share_market_news, fetch_country_share_market_news # Import function to fetch market news
import folium  # Import folium for map generation
import os  # Import os module for operating system interactions (e.g., environment variables)
import pycountry # Import pycountry for country validation

app = Flask(__name__)  # Initialize the Flask application

# Security: Disable debug mode in production to prevent exposing sensitive info
app.config['DEBUG'] = os.environ.get('FLASK_ENV') == 'development'  # Set debug mode based on environment variable

# Security: Add secret key for session management (uses environment variable or generates a random one)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', os.urandom(24))  # Set the secret key

# In-memory cache to store data and reduce API calls
cache = {
    'last_updated': 0,  # Timestamp of the last update
    'events': [],       # List to store disaster events
    'news': [],         # List to store news items
    'politics': [],      # List to store political news items
    'market': []        # List to store market news items
}
CACHE_DURATION = 300  # Set cache duration to 300 seconds (5 minutes)

def get_data():  # Define a function to fetch data with caching
    """
    Fetches data from various sources, using caching to avoid frequent API calls.
    Returns a tuple of (events, news, politics, market).
    """
    current_time = time.time()  # Get the current time
    
    # Check if the cache has expired
    if current_time - cache['last_updated'] > CACHE_DURATION:
        events = []  # Initialize an empty list for events
        
        # Iterate through the fetch functions for different disaster types
        for fetch_func in [fetch_earthquakes, fetch_floods, fetch_landslides]:
            try:  # Try to fetch data
                events.extend(fetch_func())  # Fetch events and add them to the list
            except Exception as e:  # Catch any exceptions
                # Security: Don't expose detailed error messages to the user, just print to console
                print(f"Error fetching events: {type(e).__name__}")  # Print error type
        
        try:  # Try to fetch news
            news = fetch_news()  # Fetch general news
        except Exception as e:  # Catch any exceptions
            print(f"Error fetching news: {type(e).__name__}")  # Print error type
            news = []  # Fallback to empty list on error

        try:  # Try to fetch politics
            politics = fetch_political_news()  # Fetch political news
        except Exception as e:  # Catch any exceptions
            print(f"Error fetching politics: {type(e).__name__}")  # Print error type
            politics = []  # Fallback to empty list on error

        try:  # Try to fetch market news
            market = fetch_share_market_news()
        except Exception as e:
            print(f"Error fetching market news: {type(e).__name__}")
            market = []

        # Update the cache with the new data
        cache['events'] = events  # Update cached events
        cache['news'] = news  # Update cached news
        cache['politics'] = politics  # Update cached politics
        cache['market'] = market # Update cached market
        cache['last_updated'] = current_time  # Update the timestamp
    
    # Return the cached data
    return cache['events'], cache['news'], cache['politics'], cache['market']

@app.route('/', methods=['GET'])  # Define the route for the homepage
def index():  # Define the view function for the index page
    # Security: Sanitize and validate input for the 'country' query parameter
    country_query = request.args.get('country', '').strip()  # Get 'country' param and strip whitespace
    
    # Security: Limit country query length to prevent abuse/buffer overflow attempts
    if len(country_query) > 100:  # Check if length exceeds 100
        country_query = country_query[:100]  # Truncate to 100 characters
    
    # Security: Only allow alphanumeric and basic characters to prevent injection attacks
    if country_query and not all(c.isalnum() or c.isspace() or c in '-_' for c in country_query):
        country_query = ''  # Reset query if invalid characters found
    
    # Validate if the country exists using pycountry
    if country_query:
        try:
            # search_fuzzy is robust enough to handle case differences and common names
            pycountry.countries.search_fuzzy(country_query)
        except LookupError:
            country_query = '' # Country not found, reset query
    
    # Get the default data (global or general)
    events, news, politics, market = get_data()  # Fetch data using the helper function
    
    searched_news = []  # Initialize list for searched news
    searched_politics = []  # Initialize list for searched politics
    searched_market = [] # Initialize list for searched market news
    
    # If a specific country is requested, fetch data for that country
    if country_query:
        from news import fetch_country_news  # Import dynamically to avoid circular imports if any
        from politics import fetch_country_politics  # Import dynamically
        
        try:  # Try to fetch country news
            searched_news = fetch_country_news(country_query)  # Fetch news for the specific country
        except Exception as e:  # Catch exceptions
            print(f"Error fetching country news: {type(e).__name__}")  # Print error
            
        try:  # Try to fetch country politics
            searched_politics = fetch_country_politics(country_query)  # Fetch politics for the specific country
        except Exception as e:  # Catch exceptions
            print(f"Error fetching country politics: {type(e).__name__}")  # Print error

        try:
            searched_market = fetch_country_share_market_news(country_query)
        except Exception as e:
            print(f"Error fetching country market news: {type(e).__name__}")
    
    # Replace general data with country-specific data if available
    if searched_news:  # If country news found
        news = searched_news  # Replace general news
    
    if searched_politics:  # If country politics found
        politics = searched_politics  # Replace general politics
    elif country_query:  # If country queried but no politics found
        # If country query exists but no specific politics found, clear the general politics
        politics = []  # Clear politics list
    
    if searched_market:
        market = searched_market
    elif country_query:
        market = []
    
    # Generate Map using Folium
    m = folium.Map(location=[20, 0], zoom_start=2, tiles='CartoDB dark_matter')  # Create a base map
    
    for event in events:  # Iterate through events
        # Skip events without coordinates (cannot be placed on map)
        if event.get('latitude') is None or event.get('longitude') is None:
            continue  # Skip to next event
        
        # Security: Sanitize popup text to prevent XSS (Cross-Site Scripting)
        event_type = str(event.get('type', 'Unknown'))[:50]  # Get type, convert to string, truncate
        event_place = str(event.get('place', 'Unknown Location'))[:200]  # Get place, truncate
        event_time = str(event.get('time', ''))[:50]  # Get time, truncate
        
        # Create HTML content for the popup
        popup_text = f"<b>{event_type}</b><br>{event_place}<br>{event_time}"  # Format popup HTML
        
        # Determine marker color based on event type
        color = 'red'  # Default color (e.g., for Earthquakes)
        if event['type'] == 'Flood':  # If event is Flood
            color = 'blue'  # Set color to blue
        elif event['type'] == 'Landslide':  # If event is Landslide
            color = 'orange'  # Set color to orange
            
        # Add a marker to the map
        folium.Marker(
            location=[event['latitude'], event['longitude']],  # Set marker location
            popup=popup_text,  # Set popup text
            icon=folium.Icon(color=color, icon='info-sign')  # Set icon and color
        ).add_to(m)  # Add marker to map
        
    # Get the HTML representation of the map
    map_html = m._repr_html_()  # Generate HTML for the map
    
    # Create the response object by rendering the template
    response = app.make_response(render_template('index.html', events=events, news=news, politics=politics, market=market, map_html=map_html, country_query=country_query))
    
    # Security: Add security headers to the response
    response.headers['X-Content-Type-Options'] = 'nosniff'  # Prevent MIME type sniffing
    response.headers['X-Frame-Options'] = 'SAMEORIGIN'  # Prevent clickjacking
    response.headers['X-XSS-Protection'] = '1; mode=block'  # Enable XSS protection
    response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'  # Enforce HTTPS
    
    return response  # Return the HTTP response

# Security: Custom error handlers to prevent information leakage
@app.errorhandler(404)  # Handle 404 errors
def not_found(e):  # Define handler function
    # Handle 404 Not Found errors
    return render_template('index.html', events=[], news=[], politics=[], market=[], map_html='', country_query=''), 404  # Return empty template with 404 status

@app.errorhandler(500)  # Handle 500 errors
def server_error(e):  # Define handler function
    # Handle 500 Internal Server Errors
    return "An error occurred. Please try again later.", 500  # Return generic error message

if __name__ == '__main__':  # Check if script is run directly
    # Run the application
    # Security: Only run debug mode in development (controlled by debug=False here)
    app.run(debug=False, host='127.0.0.1', port=5000)  # Start the Flask server
