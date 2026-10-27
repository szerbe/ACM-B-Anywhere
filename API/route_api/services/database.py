from datetime import datetime
import sqlite3
import os

# Automatically find the database file relative to this file's location
# Go up three directories from API/route_api/services/ to reach the root folder, then into "SQL database"
DB_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "..", "SQL database", "main.db")

def get_all_stops_from_db():
    """
    Connects to the database and fetches all physical bus stops.
    """

    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    #Query all stop names and coordinates
    cursor.execute("SELECT stop_name, latitude, longitude FROM stops")
        #can change based off of names in table
    rows = cursor.fetchall()

    connection.close()

    stops_list = []
    for row in rows:
        stops_list.append({
            "stop_name": row[0],
            "latitude": row[1],
            "longitude": row[2]
        })
    return stops_list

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

    #Case 1: No date chosen -> Default to today, at current time
    if not trip_date:
        trip_date = today_date_str
        query_time = current_time_str
    #Case 2: A date IS chosen -> Starts from that day on midnight (00:00:00)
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

    #Format the SQL results into a clean list of dictionaries
    schedule_list = []
    for row in results:
        schedule_list.append({
            "route_name": row[0],
            "arrival_time": row[1]
        })

    return schedule_list