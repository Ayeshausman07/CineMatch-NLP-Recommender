# omdb_utils.py
import requests
import urllib.parse

def get_movie_details(title, api_key):
    encoded_title = urllib.parse.quote(title)
    url = f"http://www.omdbapi.com/?t={encoded_title}&plot=full&apikey={api_key}"
    
    try:
        res = requests.get(url, timeout=5).json()
        
        if res.get("Response") == "True":
            plot = res.get("Plot", "N/A")
            poster = res.get("Poster", "N/A")
            year = res.get("Year", "N/A")
            rating = res.get("imdbRating", "N/A")
            return plot, poster, year, rating
        else:
            return "N/A", "N/A", "N/A", "N/A"
            
    except Exception as e:
        return "N/A", "N/A", "N/A", "N/A"