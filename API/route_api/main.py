from fastapi import FastAPI
from API.route_api.schemas.trip import TripRequest, TripResponse
from API.route_api.services.pathfinder import plan_trip
from API.route_api.services.location import find_closest_stop
from API.route_api.services.database import get_next_buses_for_trip_pair
from API.route_api.services.pathfinder import get_stops_for_valid_buses
from API.route_api.services.database import get_all_stops_from_db

from pydantic import BaseModel 
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="OCCT Bus Tracking & Pathfinding API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all frontend origins to connect (good for development)
    allow_credentials=True,
    allow_methods=["*"],  # Allows all HTTP methods (GET, POST, etc.)
    allow_headers=["*"],  # Allows all headers
)




# Preset coordinates for campus buildings if the user types a name instead of sharing live GPS
CAMPUS_BUILDINGS = {
    "mohawk": {"lat": 42.088, "long": -75.967},
    "susquehanna": {"lat": 42.089, "long": -75.968},
    "engineering building": {"lat": 42.087, "long": -75.965}
}

@app.get("/")
def home():
    return {"Message": "Bus API is running successfully!"}


class DummyMessage(BaseModel):
    text: str

@app.post("/api/dummy-test")
def test_connection(data: DummyMessage):
    modified_text = data.text.upper()
    return {
        "status": "success",
        "original_input": data.text,
        "modified_output": modified_text
    }




@app.post("/plan-trip", response_model=TripResponse)

def plan_trip_endpoint(request: TripRequest, trip_date: str = None):

    # 1. Resolve user starting location (Checks if they typed a building name, otherwise uses phone GPS)
    if request.user_location_name and request.user_location_name.lower() in CAMPUS_BUILDINGS:
        bldg = CAMPUS_BUILDINGS[request.user_location_name.lower()]
        user_lat, user_long = bldg["lat"], bldg["long"]
    else:
        user_lat, user_long = request.user_lat, request.user_long

    # 2. Assign destination coordinates
    dest_lat, dest_long = request.dest_lat, request.dest_long

    # 3. Hand everything off to pathfinder.py to compute the full door-to-door trip plan & schedules
    trip_plan = plan_trip(user_lat, user_long, dest_lat, dest_long, trip_date)
    
    
    return trip_plan

@app.post("/get_stop_coordinates")

def get_stop_coordinates(request: TripRequest):

    all_stops = get_all_stops_from_db()

    pickup_stop = find_closest_stop(request.user_lat, request.user_long, all_stops)
    dropoff_stop = find_closest_stop(request.dest_lat, request.dest_long, all_stops)

    valid_buses = get_next_buses_for_trip_pair(pickup_stop, dropoff_stop, request.trip_date)

    all_bus_stops_for_valid_buses = get_stops_for_valid_buses(valid_buses, pickup_stop['stop_id'], dropoff_stop['stop_id'])

    return all_bus_stops_for_valid_buses

