from fastapi import FastAPI
from API.route_api.schemas.trip import TripRequest, TripResponse
from API.route_api.services.location import find_closest_stop
from API.route_api.services.pathfinder import plan_trip

app = FastAPI(title="OCCT Bus Tracking & Pathfinding API")

# Sample stops list (will later be replaced by queries from your database/JSON files)
SAMPLE_STOPS = [
    {"name": "Mohawk", "lat": 42.088, "long": -75.967},
    {"name": "Susquehanna", "lat": 42.089, "long": -75.968},
    {"name": "Engineering Building", "lat": 42.087, "long": -75.965}
]

# Preset coordinates for campus buildings if the user types a name instead of sharing live GPS
CAMPUS_BUILDINGS = {
    "mohawk": {"lat": 42.088, "long": -75.967},
    "susquehanna": {"lat": 42.089, "long": -75.968},
    "engineering building": {"lat": 42.087, "long": -75.965}
}

@app.get("/")
def home():
    return {"Message": "Bus API is running successfully!"}

@app.post("/plan-trip", response_model=TripResponse)
def plan_trip_endpoint(request: TripRequest):
    # 1. Resolve user starting location (Checks if they typed a building name, otherwise uses phone GPS)
    if request.user_location_name and request.user_location_name.lower() in CAMPUS_BUILDINGS:
        bldg = CAMPUS_BUILDINGS[request.user_location_name.lower()]
        user_lat, user_long = bldg["lat"], bldg["long"]
    else:
        user_lat, user_long = request.user_lat, request.user_long

    # 2. Assign destination coordinates
    dest_lat, dest_long = request.dest_lat, request.dest_long

    # 3. Find the nearest pickup stop using the resolved starting coordinates
    pickup_stop = find_closest_stop(user_lat, user_long, SAMPLE_STOPS)
    
    # 4. Find the nearest drop-off stop using the destination's coordinates
    dropoff_stop = find_closest_stop(dest_lat, dest_long, SAMPLE_STOPS)
    
    # 5. Generate the route plan between those two stops
    trip_plan = plan_trip(pickup_stop, dropoff_stop)
    
    return trip_plan