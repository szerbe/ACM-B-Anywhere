#Jean Luc 10/20
#What it does: Handles the GPS math. It uses the Haversine formula to compute physical distances between coordinates, allowing you to match a user's phone location to the closest physical bus stop in your data.
#
import math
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