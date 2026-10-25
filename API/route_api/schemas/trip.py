#Jean Luc 10/20
#What it does: The primary entry point for the FastAPI server. Sets up the application routes, handles location resolution (building names to coordinates), and coordinates pathfinding.

from pydantic import BaseModel
from typing import Optional

class TripRequest(BaseModel):
    # Supports either a typed campus building name or live GPS coordinates from the phone
    user_location_name: Optional[str] = None  # e.g., "Mohawk"
    #should we have preplanned locations from them to select from if they don't want to share location services?
    user_lat: Optional[float] = None
    user_long: Optional[float] = None
    
    destination_name: str  # the address
    dest_lat: Optional[float] = None
    dest_long: Optional[float] = None

class TripResponse(BaseModel):
    pickup_stop: str
    dropoff_stop: str
    route_name: str
    pickup_time: str
    eta: str
    available_buses: list = []