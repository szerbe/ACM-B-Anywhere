# Jean Luc 10/20
# Description: Houses core routing and pathfinding algorithms for transit.
# Computes first-mile walk, bus trip, and last-mile walk distances using universal lat/long keys.

from datetime import datetime

# 1. Import distance math and closest-stop finder from location.py
from API.route_api.services.location import calculate_distance, find_closest_stop

# 2. Import database query functions
from API.route_api.services.database import get_all_stops_from_db, get_next_buses_for_trip_pair


def plan_trip(user_lat: float, user_long: float, dest_lat: float, dest_long: float, trip_date: str = None) -> dict:
    """
    Computes a complete door-to-door transit plan:
    1. Resolves user coordinates to the closest pickup bus stop.
    2. Resolves destination coordinates to the closest drop-off bus stop.
    3. Calculates First-Mile, Bus Trip, and Last-Mile distances using universal lat/long.
    4. Queries the database for valid direct buses.
    """
    
    # Step A: Get all physical stops from the database (returned with 'lat' and 'long' keys)
    all_stops = get_all_stops_from_db()
    
    # Step B: Find the closest bus stop to the user's current GPS location
    pickup_stop = find_closest_stop(user_lat, user_long, all_stops)
    
    # Step C: Find the closest bus stop to the final destination GPS coordinates
    dropoff_stop = find_closest_stop(dest_lat, dest_long, all_stops)
    
    # STEP D: CALCULATE THE THREE SEPARATE DISTANCES
    
    # 1. First-Mile Walk: User's GPS -> Pickup Stop
    first_mile_km = calculate_distance(user_lat, user_long, pickup_stop['lat'], pickup_stop['long'])
    
    # 2. Bus Trip Distance: Pickup Stop -> Drop-off Stop, this is the distance the bus will travel between the two stops
    bus_trip_km = calculate_distance(pickup_stop['lat'], pickup_stop['long'], dropoff_stop['lat'], dropoff_stop['long'])
    
    # 3. Last-Mile Walk: Drop-off Stop -> Final Destination GPS
    last_mile_km = calculate_distance(dropoff_stop['lat'], dropoff_stop['long'], dest_lat, dest_long)
    
    # -----------------------------------------------------------------------------------

    # Step E: Query the database for buses servicing BOTH stops in order
    valid_buses = get_next_buses_for_trip_pair(pickup_stop['stop_name'], dropoff_stop['stop_name'], trip_date)
    
    best_route_name = "No active route found"
    next_pickup_time = "N/A"
    
    # Step F: Grab the soonest upcoming bus
    if valid_buses:
        best_route_name = valid_buses[0]["route_name"]
        next_pickup_time = valid_buses[0]["arrival_time"]

    # Step G: Estimate bus transit travel time (~30 km/h average speed)
    bus_travel_time_minutes = round((bus_trip_km / 30.0) * 60)

    # Step H: Return the comprehensive door-to-door trip plan
    return {
        "user_location": {"lat": user_lat, "long": user_long},
        "final_destination": {"lat": dest_lat, "long": dest_long},
        "pickup_stop": pickup_stop['stop_name'],
        "dropoff_stop": dropoff_stop['stop_name'],
        "first_mile_walk_km": round(first_mile_km, 2),
        "bus_trip_km": round(bus_trip_km, 2),
        "last_mile_walk_km": round(last_mile_km, 2),
        "route_name": best_route_name,
        "pickup_time": next_pickup_time,
        "bus_eta": f"Approx. {bus_travel_time_minutes} minutes",
        "available_buses_count": len(valid_buses) if valid_buses else 0
    }
    # Might want it to return all buses that are available for the trip pair, so the user can decide which one works best for them.