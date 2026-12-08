from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from API.route_api.schemas.trip import TripRequest, TripResponse
from API.route_api.services.database import get_all_stops_from_db, get_next_buses_for_trip_pair
from API.route_api.services.location import find_closest_stop, get_coordinates_from_address
from API.route_api.services.pathfinder import get_stops_for_valid_buses, plan_trip

app = FastAPI(title="OCCT Bus Tracking & Pathfinding API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all frontend origins to connect (good for development)
    allow_credentials=True,
    allow_methods=["*"],  # Allows all HTTP methods (GET, POST, etc.)
    allow_headers=["*"],  # Allows all headers
)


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
        "modified_output": modified_text,
    }

@app.post("/make-address-into-coordinates")
def address_to_coordinates(request: TripRequest):
    ulat, ulong = get_coordinates_from_address(request.user_location_name)
    dlat, dlong = get_coordinates_from_address(request.destination_name)
    return {"ulatitude": ulat, "ulongitude": ulong, "dlatitude": dlat, "dlongitude": dlong}

@app.post("/plan-trip", response_model=TripResponse)
def plan_trip_endpoint(request: TripRequest, trip_date: str = None):
    user_lat, user_long = request.user_lat, request.user_long
    if (user_lat is None or user_long is None) and request.user_location_name:
        user_lat, user_long = get_coordinates_from_address(request.user_location_name)

    dest_lat, dest_long = request.dest_lat, request.dest_long
    if (dest_lat is None or dest_long is None) and request.destination_name:
        dest_lat, dest_long = get_coordinates_from_address(request.destination_name)

    if user_lat is None or dest_lat is None or user_long is None or dest_long is None:
        raise HTTPException(
            status_code=400,
            detail="Could not determine coordinates for origin or destination.",
        )

    effective_date = trip_date or request.trip_date
    trip_plan = plan_trip(user_lat, user_long, dest_lat, dest_long, effective_date)
    return trip_plan


@app.post("/get-stop-coordinates")
def get_stop_coordinates(request: TripRequest):
    user_lat, user_long = request.user_lat, request.user_long
    if (user_lat is None or user_long is None) and request.user_location_name:
        user_lat, user_long = get_coordinates_from_address(request.user_location_name)

    dest_lat, dest_long = request.dest_lat, request.dest_long
    if (dest_lat is None or dest_long is None) and request.destination_name:
        dest_lat, dest_long = get_coordinates_from_address(request.destination_name)

    if user_lat is None or dest_lat is None or user_long is None or dest_long is None:
        raise HTTPException(
            status_code=400,
            detail="Could not determine coordinates for origin or destination.",
        )

    all_stops = get_all_stops_from_db()

    pickup_stop = find_closest_stop(user_lat, user_long, all_stops)
    dropoff_stop = find_closest_stop(dest_lat, dest_long, all_stops)

    if not pickup_stop or not dropoff_stop:
        raise HTTPException(status_code=404, detail="No nearby bus stops found.")

    valid_buses = get_next_buses_for_trip_pair(
        pickup_stop["stop_name"],
        dropoff_stop["stop_name"],
        request.trip_date,
    )

    all_bus_stops_for_valid_buses = get_stops_for_valid_buses(
        valid_buses,
        pickup_stop["stop_id"],
        dropoff_stop["stop_id"],
    )
    return all_bus_stops_for_valid_buses