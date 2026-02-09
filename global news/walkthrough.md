# Nepal Monitor System Walkthrough

## 1. System Overview
**Nepal Monitor** is a real-time web application designed to track natural disasters (earthquakes, floods, landslides) and monitor news/political updates globally, with a specific focus on Nepal. It aggregates data from multiple sources and presents it on an interactive dashboard.

## 2. Architecture
The application follows a standard **Model-View-Controller (MVC)** pattern (simplified):
- **Backend (Controller)**: Built with **Flask** (Python). It handles data fetching, processing, caching, and routing.
- **Frontend (View)**: HTML5 (`templates/index.html`) and CSS3 (`static/style.css`). It displays the data and map.
- **Data (Model)**: Data is fetched in real-time from external RSS feeds and APIs, then cached in memory.

## 3. Key Components

### A. Core Application (`app.py`)
This is the entry point. It:
- Initializes the Flask app.
- **Routes**: Defines the `/` route to serve the dashboard.
- **Caching**: Implements a simple in-memory cache (`cache` dictionary) to store data for 5 minutes (`CACHE_DURATION = 300`), preventing API rate limits.
- **Validation**: Uses `pycountry` to validate user search queries for country names.
- **Map Generation**: Uses `folium` to create an interactive map with markers for disasters.

### B. Data Fetchers (Modules)
The system uses modular Python files to fetch specific types of data:
- **`news.py`**: Fetches general news from RSS feeds (BBC, CNN, Al Jazeera, etc.) and Google News for specific countries.
- **`politics.py`**: Similar to `news.py` but filters for political content.
- **`earthquake.py`**: Fetches earthquake data (likely from USGS or similar APIs).
- **`flood.py` & `landslide.py`**: Modules designed to fetch flood and landslide data.

### C. User Interface
- **`templates/index.html`**: The Jinja2 template that renders the dashboard. It dynamically displays lists of events, news, and the map based on data passed from `app.py`.
- **`static/style.css`**: Contains the styling for the "glassmorphism" dark UI theme.

## 4. Data Flow
1.  **User Request**: User visits `/` or searches for a country (e.g., `/?country=Nepal`).
2.  **Validation**: `app.py` checks if the country exists using `pycountry`.
3.  **Data Fetching**:
    *   **Cache Check**: If data is fresh (< 5 mins old), it's loaded from memory.
    *   **Fresh Fetch**: If cache is stale, `fetch_news()`, `fetch_earthquakes()`, etc., are called.
4.  **Processing**:
    *   Disaster events are converted into Map Markers.
    *   News items are filtered and formatted.
5.  **Rendering**: Flask renders `index.html` with the processed data and the generated Map HTML.
6.  **Response**: The user sees the dashboard.

## 5. External Libraries
- **`flask`**: Web server framework.
- **`feedparser`**: Parses RSS feeds for news.
- **`folium`**: Generates the Leaflet.js map.
- **`pycountry`**: Validates country names.
- **`requests`**: Makes HTTP requests to APIs.
