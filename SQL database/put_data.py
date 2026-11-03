#put data into the databse
import sqlite3
import json
from pathlib import Path
from utils import *
from SQL_injection_guard import *
from get_data import *
from database_funcs import *


connection = open_connection()#see database_funcs
cursor = connection.cursor()
#for the specified trip ID set the specified day to False/0.
def set_day_to_false(trip_id: int, day: int) -> None:
    cursor.execute("UPDATE Trips SET " + get_day_str(day) + " = 0 WHERE ID = ?", [trip_id])

#import ONLY the bus stops. Assumes the stops are all in a list in the key "Schedule"
def import_stops(path_to_json: str, verbose=False) -> None:
    dic = json_to_dict(path_to_json)
    stops = dic["Schedule"]
    for stop in stops:
        stop_l = [stop]
        msg = ""
        if (get_num_rows("Stops", "Name", stop)):
            msg = stop + " already exists"
        else:
            cursor.execute("INSERT INTO stops (Name) VALUES (?)", stop_l)
            msg = "Added " + stop
        if verbose:
            print(msg)
    connection.commit()
#import stops and trips, but not routes
#day is day of the week (0 = Sun, 6 = Sat)
def import_stops_trips(path_to_json: str, day: int, route_id: int, verbose=False) -> None:
    dic = json_to_dict(path_to_json)
    stops = dic["Schedule"]
    if verbose:
        print("Stops = " + str(stops))
    for stop_name, times in stops.items():
        if verbose:
            print(f"Current iteration: stop_name = {stop_name}, times = {times}")
        #create stop if necessary
        if not get_num_rows("Stops", "Name", stop_name):#if the stop does not exist in the database, create it
            cursor.execute("INSERT INTO stops (Name) VALUES (?)", [stop_name])#Put the stop into a list (with 1 element) before inserting it
            if verbose:
                print(f"{stop_name} doesn't exist in the database. Creating it with no times.")
        elif verbose:
            print(f"{stop_name} already exists in the database.")
        stop_id = get_stop_id(stop_name)
        if verbose:
            print(f"stop_id = {stop_id}")
        #create/update trip if necessary

        #If there are times for the new trip, iterate:
            #if ∃ a no-time entry
                #set the current day in the old entry to 0
                #if there are no other days
                    #replace the entry and make sure to set the current day back to 1
                #else (there are other days)
                    #add the entry
            #else (∃ a timed entry) or (no trip exists)
                #add the new entry (add the trip for this day)
        #else (new entry has no times)
            #if there are no times for the route for any day:
                #add the trip for this day
            #elif ∃ a no-time entry
                #include this day in the no-time entry
            #else (∃ a timed entry)
                #do nothing

        if verbose:
            print("times = " + times)
        #If there are times for the new trip, iterate: (not an actual iteration)
        if times:
            times_old = get_times(stop_id, route_id)
            if verbose:
                print(f"Times exist for the new trip. times_old = {times_old}")
            #if ∃ a no-time entry
            if None in times_old:
                assert(sum(1 for t in times_old if t is None) == 1)#make sure there is only one null element in times
                trip_id = find_null_trip(stop_id, route_id)
                #set the current day in the old entry to 0
                set_day_to_false(trip_id, day)
                if verbose:
                    print(f"Found exactly one no-time entry with stop_id = {stop_id}, route_id = {route_id} and set {get_day_str(day)} to 0.")
                #if there are no other days
                    #replace the entry and make sure to set the current day back to 1
                #else (there are other days)
                    #add the entry
            #else (∃ a timed entry) or (no trip exists)
                #add the new entry (add the trip for this day)
                cursor.execute("INSERT INTO Trips (Stop_ID, Route_ID, " + get_day_str(day) + ") VALUES (?, ?, 1)", [stop_id, route_id])
        #else (new entry has no times)
        else:
            #if there are no times for the route for any day:
                #add the trip for this day
            #elif ∃ a no-time entry
                #include this day in the no-time entry
            #else (∃ a timed entry)
                #do nothing


# import_stops("../Routes/Friday/Campus Shuttle.json", True)