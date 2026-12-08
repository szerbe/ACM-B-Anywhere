from datetime import datetime
import sqlite3
import os

# Automatically find the database file relative to this file's location
# Go up three directories from API/route_api/services/ to reach the root folder, then into "SQL database"
DB_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "..", "SQL database", "main.db")

DAY_COLUMNS = ["Sun", "Mon", "Tues", "Wed", "Thurs", "Fri", "Sat"]


def _resolve_day_column(trip_date: str = None) -> str:
    if trip_date:
        cleaned_date = trip_date.strip()
        for fmt in ("%Y-%m-%d", "%m/%d/%Y"):
            try:
                parsed_date = datetime.strptime(cleaned_date, fmt)
                return DAY_COLUMNS[(parsed_date.weekday() + 1) % 7]
            except ValueError:
                continue
        raise ValueError(f"Unsupported trip_date format: {trip_date}")

    now = datetime.now()
    return DAY_COLUMNS[(now.weekday() + 1) % 7]


def get_all_stops_from_db():
    """
    Connects to the database and fetches all physical bus stops.
    """
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("SELECT Name, Lat, Long, ID FROM Stops")
    rows = cursor.fetchall()

    connection.close()

    stops_list = []
    for row in rows:
        stops_list.append({
            "stop_id": row[3],
            "stop_name": row[0],
            "lat": row[1],
            "long": row[2],
        })
    return stops_list


def get_next_buses_for_trip_pair(pickup_stop_name: str, dropoff_stop_name: str, trip_date: str = None):
    if not pickup_stop_name or not dropoff_stop_name:
        return []

    day_col = _resolve_day_column(trip_date)
    if day_col not in DAY_COLUMNS:
        return []

    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    query = f"""
        SELECT
            t1.ID AS trip_id,
            r.Name AS route_name,
            t1.Time AS pickup_time,
            t2.Time AS dropoff_time,
            r.ID AS route_id,
            s1.ID AS pickup_stop_id,
            s2.ID AS dropoff_stop_id
        FROM Trips t1
        JOIN Routes r ON t1.Route_ID = r.ID
        JOIN Stops s1 ON t1.Stop_ID = s1.ID
        JOIN Trips t2 ON t1.Route_ID = t2.Route_ID
        JOIN Stops s2 ON t2.Stop_ID = s2.ID
        WHERE LOWER(TRIM(s1.Name)) = LOWER(TRIM(?))
          AND LOWER(TRIM(s2.Name)) = LOWER(TRIM(?))
          AND s1.ID != s2.ID
          AND t1.ID < t2.ID
          AND t1.{day_col} = 1
          AND t2.{day_col} = 1
        ORDER BY t1.ID ASC
    """

    cursor.execute(query, (pickup_stop_name, dropoff_stop_name))
    results = cursor.fetchall()

    route_stops_cache = {}
    schedule_list = []

    for row in results:
        route_id = row[4]

        if route_id not in route_stops_cache:
            cursor.execute(
                """
                SELECT s.ID, s.Name, s.Lat, s.Long, MIN(t.ID) AS first_seq
                FROM Trips t
                JOIN Stops s ON t.Stop_ID = s.ID
                WHERE t.Route_ID = ?
                GROUP BY s.ID, s.Name, s.Lat, s.Long
                ORDER BY first_seq ASC
                """,
                (route_id,),
            )
            route_stop_rows = cursor.fetchall()
            route_stops_cache[route_id] = [
                {
                    "stop_id": s_row[0],
                    "stop_name": s_row[1],
                    "lat": s_row[2],
                    "long": s_row[3],
                }
                for s_row in route_stop_rows
            ]

        schedule_list.append({
            "trip_id": row[0],
            "route_name": row[1],
            "arrival_time": row[3] or row[2],
            "stops": route_stops_cache[route_id],
        })

    connection.close()
    return schedule_list


# Old Code
# Gets the time for just one stop, not a trip pair. This is useful for showing the user all upcoming buses for a specific stop, but not for noth pick up stop and drop off stop.
def get_next_bus_times_for_stop(stop_name: str, trip_date: str = None):
    """
    Queries upcoming bus arrivals for a specific stop using a multi-table JOIN.
    Returns a sorted list of route names and arrival times.
- If no date is given, defaults to today, starting from the current time (right now)
- If a date is given (past or future), uses that date from the beginning of the day (00:00:00)
    """

    now = datetime.now()
    today_date_str = now.strftime("%Y-%m-%d")
    current_time_str = now.strftime("%H:%M:%S")

    # Case 1: No date chosen -> Default to today, at current time
    if not trip_date:
        trip_date = today_date_str
        query_time = current_time_str
    # Case 2: A date IS chosen -> Starts from that day on midnight (00:00:00)
    else:
        query_time = "00:00:00"

    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    query = """
        SELECT r.route_name, st.arrival_time
        FROM stop_times st
        JOIN stops s ON st.stop_id = s.stop_id
        JOIN trips t ON st.trip_id = t.trip_id
        JOIN routes r ON t.route_id = r.route_id
        JOIN calendar c ON t.service_id = c.service_id
        WHERE s.stop_name = ? 
          AND c.start_date <= ? AND c.end_date >= ?
          AND st.arrival_time >= ?
        ORDER BY st.arrival_time ASC
    """

    cursor.execute(query, (stop_name, trip_date, trip_date, query_time))
    results = cursor.fetchall()
    connection.close()

    # Format the SQL results into a clean list of dictionaries
    schedule_list = []
    for row in results:
        schedule_list.append({
            "route_name": row[0],
            "arrival_time": row[1]
        })

    return schedule_list
# End of Old Code