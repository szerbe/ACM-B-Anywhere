# Jean Luc 10/20
# Description: Houses core routing and pathfinding algorithms for transit.
# Utilizes distance heuristics and database queries to find the most efficient direct bus route.

from datetime import datetime

# 1. Import distance/Haversine math from location.py
from API.route_api.services.location import calculate_distance

# 2. Import database query function to get upcoming bus arrivals
from API.route_api.services.database import get_next_bus_times_for_stop

def plan_trip(pickup_stop: dict, dropoff_stop: dict, trip_date: str = None) -> dict:
    """
    Computes the optimal direct route, distance, pickup time, and ETA between 
    the resolved pickup stop and the closest drop-off stop using schedule data.
    """
    
    # Step A: Calculate direct straight-line (Haversine) distance between pickup and dropoff stops
    straight_line_distance_km = calculate_distance(
        pickup_stop['lat'], pickup_stop['lon'], 
        dropoff_stop['lat'], dropoff_stop['lon']
    )
    
    # Step B: Query the database for all upcoming buses at the pickup stop
    upcoming_buses = get_next_bus_times_for_stop(pickup_stop['name'], trip_date)
    
    best_route_name = "No active route found"
    next_pickup_time = "N/A"
    
    # Step C: Evaluate upcoming buses to find the soonest matching direct route
    if upcoming_buses:
        for bus in upcoming_buses:
            # Check if this bus route services your target drop-off stop 
            # (using .get() safely with a fallback to the drop-off stop name)
            if bus.get("destination_stop", dropoff_stop['name']) == dropoff_stop['name']:
                best_route_name = bus["route_name"]
                next_pickup_time = bus["arrival_time"]
                break  # Found the soonest valid bus, exit the loop immediately!

    # Step D: Calculate estimated travel time (assuming ~30 km/h average bus speed)
    average_speed_kmh = 30.0
    travel_time_hours = straight_line_distance_km / average_speed_kmh
    travel_time_minutes = round(travel_time_hours * 60)

    # Step E: Return the comprehensive structured trip plan
    return {
        "pickup_stop": pickup_stop['name'],
        "dropoff_stop": dropoff_stop['name'],
        "distance_km": round(straight_line_distance_km, 2),
        "route_name": best_route_name,
        "pickup_time": next_pickup_time,
        "eta": f"Approx. {travel_time_minutes} minutes ({round(straight_line_distance_km, 2)} km)",
        "available_buses_count": len(upcoming_buses) if upcoming_buses else 0
    }