#Jean Luc 10/20
#What it does: The primary entry point for the FastAPI server. Sets up the application routes, handles location resolution (building names to coordinates), and coordinates pathfinding.

from pydantic import BaseModel
from typing import Optional, Dict, List, Any
from datetime import datetime

class TripRequest(BaseModel):
    # Supports either a typed campus building name or live GPS coordinates from the phone
    user_location_name: Optional[str] = None  # e.g., "Mohawk"
    user_lat: Optional[float] = None
    user_long: Optional[float] = None
    
    destination_name: Optional[str] = None  # the address
    dest_lat: Optional[float] = None
    dest_long: Optional[float] = None

    trip_date: Optional[str] = None 

class TripResponse(BaseModel):
    pickup_stop: str
    dropoff_stop: str
    route_name: str
    pickup_time: str
    eta: str
    available_buses: list = []
    user_location: Optional[Dict[str, float]] = None
    final_destination: Optional[Dict[str, float]] = None
    first_mile_walk_km: Optional[float] = None
    bus_trip_km: Optional[float] = None
    last_mile_walk_km: Optional[float] = None
    bus_eta: Optional[str] = None
    available_buses_count: Optional[int] = None