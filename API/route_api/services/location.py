#Jean Luc 10/20
#What it does: Handles the GPS math. It uses the Haversine formula to compute physical distances between coordinates, allowing you to match a user's phone location to the closest physical bus stop in your data.
#
import math
import requests
from typing import Optional, Tuple
#look into A* to find closest stops
#google api can give walking routes.
def calculate_distance(lat1: float, long1: float, lat2: float, long2: float) -> float:
    """Calculates the distance in kilometers between two GPS coordinates on Earth."""
    R = 6371.0  # Radius of Earth in km
    dlat = math.radians(lat2 - lat1)
    dlong = math.radians(long2 - long1)
    a = (math.sin(dlat / 2) ** 2 +
         math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlong / 2) ** 2)
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c

def find_closest_stop(user_lat: float, user_long: float, stops_list: list[dict]) -> dict:
    """Scans a list of stops and returns the one closest to the user's coordinates."""
    closest_stop = None
    min_distance = float('inf')

    for stop in stops_list:
        dist = calculate_distance(user_lat, user_long, stop['lat'], stop['long'])
        if dist < min_distance:
            min_distance = dist
            closest_stop = stop

    return closest_stop


def get_coordinates_from_address(address: str) -> Optional[Tuple[float, float]]:
    """
    Takes in an address, then uses latlng api to get the coordinates. Returns a tuple of (latitude, longitude).
    """

    # Checks if the user typs in a campus building name, and appends "Binghamton University" to the query if so.  
    # This allows for it to find the correct coordinates for campus buildings without needing to type the full address.
    address_clean = address.strip()
    campus_keywords = ["mohawk", "hinman", "dickinson", "newing", "ciw", "library"]
    
    if address_clean.lower() in campus_keywords:
        query_address = f"{address_clean}, Binghamton University"
    else:
        query_address = address_clean


    url = "https://api.latlng.work/api"

    params = {
        'q': query_address,
        'limit': 1
    }

    headers = {
        'X-Api-Key': "latlng_ynzir8djts69ns7pgg3lnbsradooadeh"
    }

    try:
        response = requests.get(url, params=params, headers=headers)
        if response.status_code == 200:
            data = response.json()

            features = data.get('features', [])
            if features:
                coordinates = features[0]['geometry']['coordinates']
                lat = float(coordinates[1])  # Latitude is the second element
                long = float(coordinates[0])  # Longitude is the first element
                return (lat, long)
            
    except Exception as e:
        print(f"Geocoding error: {e}")
        
        return None, None  # Return None if the address couldn't be geocoded)