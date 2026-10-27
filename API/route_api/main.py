from fastapi import FastAPI
from API.route_api.schemas.trip import TripRequest, TripResponse
from API.route_api.services.location import find_closest_stop
from API.route_api.services.pathfinder import plan_trip
from API.route_api.services.database import get_all_stops_from_db, get_next_bus_times_for_stop

app = FastAPI(title="OCCT Bus Tracking & Pathfinding API")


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
def plan_trip_endpoint(request: TripRequest, trip_date: str = None):
    # 1. Resolve user starting location (Checks if they typed a building name, otherwise uses phone GPS)
    if request.user_location_name and request.user_location_name.lower() in CAMPUS_BUILDINGS:
        bldg = CAMPUS_BUILDINGS[request.user_location_name.lower()]
        user_lat, user_long = bldg["lat"], bldg["long"]
    else:
        user_lat, user_long = request.user_lat, request.user_long

    # 2. Assign destination coordinates
    dest_lat, dest_long = request.dest_lat, request.dest_long

    # 3. Fetch live stops from the SQLite database
    live_stops = get_all_stops_from_db()

    # 4. Find the nearest pickup stop using live database stops
    pickup_stop = find_closest_stop(user_lat, user_long, live_stops)
    
    # 5. Find the nearest drop-off stop using live database stops
    dropoff_stop = find_closest_stop(dest_lat, dest_long, live_stops)
    
    # 6. Query the database for upcoming bus times at the pickup stop using our 2-case date logic
    upcoming_buses = get_next_bus_times_for_stop(pickup_stop["name"], trip_date)

    # 7. Generate the route plan between those two stops
    trip_plan = plan_trip(pickup_stop, dropoff_stop)
    
    trip_plan["available_buses"] = upcoming_buses
    
    return trip_plan