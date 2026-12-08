#Jean Luc 10/20
#What it does: Handles the GPS math. It uses the Haversine formula to compute physical distances between coordinates, allowing you to match a user's phone location to the closest physical bus stop in your data.
#
import math
import requests
from typing import Dict, List, Optional, Tuple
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

def find_closest_stop(user_lat: float, user_long: float, stops_list: List[Dict]) -> Optional[Dict]:
    """Scans a list of stops and returns the one closest to the user's coordinates."""
    closest_stop = None
    min_distance = float('inf')

    for stop in stops_list:
        if stop.get("lat") is None or stop.get("long") is None:
            continue

        dist = calculate_distance(user_lat, user_long, stop['lat'], stop['long'])
        if dist < min_distance:
            min_distance = dist
            closest_stop = stop

    return closest_stop

CAMPUS_BUILDINGS = {
    "engineering building": {
        "lat": 42.0873059,
        "long": -75.9679484
    },
    "newing": {
        "lat": 42.0885026,
        "long": -75.9624035
    },
    "couper administration": {
        "lat": 42.0895837,
        "long": -75.9667213
    },
    "university union": {
        "lat": 42.0878148,
        "long": -75.9669597
    },
    "innovative technologies complex (itc)": {
        "lat": 42.093515,
        "long": -75.9596282
    },
    "itc": {
        "lat": 42.093515,
        "long": -75.9596282
    },
    "university downtown center": {
        "lat": 42.0957926,
        "long": -75.9149564
    },
    "udc": {
        "lat": 42.0957926,
        "long": -75.9149564
    },
    "west gym": {
        "lat": 42.0917267,
        "long": -75.9709546
    },
    "east gym": {
        "lat": 42.0888,
        "long": -75.9685
    },
    "mcguire / physical facilities": {
        "lat": 42.0901728,
        "long": -75.973354
    },
    "physical facilities": {
        "lat": 42.0901728,
        "long": -75.973354
    },
    "bunn hill / bunn hill access rd": {
        "lat": 42.0906659,
        "long": -75.9730082
    },
    "decker health services": {
        "lat": 42.0885,
        "long": -75.968
    },
    "hinman / academic a": {
        "lat": 42.086667,
        "long": -75.971944
    },
    "academic a / hinman": {
        "lat": 42.086667,
        "long": -75.971944
    },
    "parking garage / lot d": {
        "lat": 42.0892,
        "long": -75.964
    },
    "mohawk": {
        "lat": 42.086628,
        "long": -75.966207
    },
    "dickinson": {
        "lat": 42.0905,
        "long": -75.9655
    },
    "susquehanna": {
        "lat": 42.0882,
        "long": -75.9755
    },
    "hillside": {
        "lat": 42.0876,
        "long": -75.9786
    },
    "mountainview": {
        "lat": 42.0848,
        "long": -75.9704
    },
    "clearview": {
        "lat": 42.0852,
        "long": -75.972
    },
    "ciw": {
        "lat": 42.086628,
        "long": -75.966207
    },
    "college in the woods": {
        "lat": 42.086628,
        "long": -75.966207
    }
}


def get_coordinates_from_address(address: str) -> Optional[Tuple[float, float]]:
    """
    Takes in an address, checks CAMPUS_BUILDINGS first, and falls back to latlng api.
    Returns a tuple of (latitude, longitude).
    """
    if not address or not address.strip():
        return None, None

    address_clean = address.strip()
    address_lower = address_clean.lower()

    if address_lower in CAMPUS_BUILDINGS:
        coords = CAMPUS_BUILDINGS[address_lower]
        return (float(coords["lat"]), float(coords["long"]))

    campus_keywords = [
        "mohawk",
        "hinman",
        "dickinson",
        "newing",
        "ciw",
        "library",
        "engineering",
        "susquehanna",
        "hillside",
        "mountainview",
        "clearview",
        "union",
        "couper",
        "gym",
        "itc",
        "decker",
    ]

    if any(keyword in address_lower for keyword in campus_keywords):
        query_address = f"{address_clean}, Binghamton University"
    else:
        query_address = address_clean

    url = "https://api.latlng.work/api"

    params = {
        "q": query_address,
        "limit": 1,
    }

    headers = {
        "X-Api-Key": "latlng_ynzir8djts69ns7pgg3lnbsradooadeh",
    }

    try:
        response = requests.get(url, params=params, headers=headers, timeout=5)
        if response.status_code == 200:
            data = response.json()

            features = data.get("features", [])
            if features:
                coordinates = features[0].get("geometry", {}).get("coordinates")
                if isinstance(coordinates, list) and len(coordinates) >= 2:
                    lat = float(coordinates[1])  # Latitude is the second element
                    long = float(coordinates[0])  # Longitude is the first element
                    return (lat, long)
    except Exception as e:
        print(f"Geocoding error: {e}")

    return None, None  # Return None if the address couldn't be geocoded