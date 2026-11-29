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
#does not work from Stops.json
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
            connection.commit()
        elif verbose:
            print(f"{stop_name} already exists in the database.")
        stop_id = get_stop_id(stop_name)
        if verbose:
            print(f"Found stop id: stop_id = {stop_id}")
        #create/update trip if necessary

        #"∃" is shorthand for "there exists"
        #If there are times for the new trip, iterate:
            #if ∃ a no-time entry
                #if other days are all 0
                    #replace the entry
                #else (at least one other day is non-zero)
                    #set the current day in the old entry to 0
                    #add the entry
            #else (∃ only timed entries) or (no trip exists)
                #if nothing with the same stop ID, route ID, and time exist
                    #add the new entry (add the trip for this day)
        #else (new entry has no times)
            #if there are no times for the route for any day:
                #add the trip for this day
            #elif ∃ a no-time entry
                #include this day in the no-time entry
            #else (∃ a timed entry)
                #do nothing

        if verbose:
            print("times = " + str(times))
        times_old = get_times(stop_id, route_id)
        #If there are times for the new trip, iterate: (not an actual iteration)
        if times:

            def ins(time: str) -> None:
                row_contents = [time, stop_id, route_id, 0, 0, 0, 0, 0, 0, 0]
                row_contents[day + sun_offset - 1] = 1
                cursor.execute("INSERT INTO Trips (Time, Stop_ID, Route_ID, Sun, Mon, Tues, Wed, Thurs, Fri, Sat) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", row_contents)
                if verbose:
                    print(f"Added trip with contents {row_contents}.")
            def insert() -> None:
                for time in times:
                    if not cursor.execute("SELECT * FROM Trips WHERE Time=? AND Stop_ID=? AND Route_ID=?", [time, stop_id, route_id]).fetchone():#if an entry doesn't exist
                        ins(time)
                    else:
                        #merge it
                        data = cursor.execute("SELECT * FROM Trips WHERE Time=? AND Stop_ID=? AND Route_ID=? ORDER BY ID", [time, stop_id, route_id]).fetchall()
                        cursor.execute(f"UPDATE Trips SET {get_day_str(day)} = 1 WHERE Time=? AND Stop_ID=? AND Route_ID=?", [time, stop_id, route_id])
            def insert_skip_check() -> None:
                for time in times:
                    ins(time)
            if verbose:
                print(f"Times exist for the new trip. times_old = {times_old}")
            #if ∃ a no-time entry
            if None in times_old:
                assert(sum(1 for t in times_old if t is None) == 1)#make sure there is only one null element in times
                trip_id = find_null_trip(stop_id, route_id)
                if verbose:
                    print(f"Found exactly one no-time entry with stop_id = {stop_id}, route_id = {route_id}.")

                
                other_days_all_0 = False
                for d in get_days(trip_id):
                    if d == day:
                        continue
                    if d != 0:
                        other_days_all_0 = True
                        break
                if verbose:
                    print(f"other_days_all_0 = {other_days_all_0}")
                
                #if other days are all 0
                if other_days_all_0:
                    #replace the entry
                    cursor.execute("DELETE FROM Trips WHERE ID = ?", [trip_id])
                    if verbose:
                        print(f"Deleted trip {trip_id}.")
                    insert_skip_check()
                #else (at least one other day is non-zero)
                else:
                    #set the current day in the old entry to 0
                    set_day_to_false(trip_id, day)
                    #add the entry
                    insert_skip_check()
            #else (∃ only timed entries) or (no trip exists)
            else:
                #if nothing with the same stop ID, route ID, and time exist
                    #add the new entry (add the trip for this day)
                    insert()
                #cursor.execute("INSERT INTO Trips (Stop_ID, Route_ID, " + get_day_str(day) + ") VALUES (?, ?, 1)", [stop_id, route_id])
        #else (new entry has no times)
        else:
            #if there are no times for the route for any day:
            if not times_old:
                #add the trip for this day
                row_contents = [stop_id, route_id, 0, 0, 0, 0, 0, 0, 0]
                row_contents[day + sun_offset - 2] = 1
                cursor.execute("INSERT INTO Trips (Stop_ID, Route_ID, Sun, Mon, Tues, Wed, Thurs, Fri, Sat) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)", row_contents)
                if verbose:
                    print(f"Added (untimed) trip with contents {row_contents}.")
            #elif ∃ a no-time entry
            elif None in times_old:
                assert(sum(1 for t in times_old if t is None) == 1)#make sure there is only one null element in times
                #include this day in the no-time entry
                trip_id = find_null_trip(stop_id, route_id)
                cursor.execute("UPDATE Trips SET " + get_day_str(day) + " = 1 WHERE ID = ?", [trip_id])
                if verbose:
                    print(f"Included {get_day_str(day)} in entry with ID {trip_id}.")
            #else (∃ a timed entry)
                #do nothing
    if verbose:
        print("Done")
    connection.commit()

#remove all duplicate entries (i.e., entries that share a time, stop id, and route id)
def remove_duplicate_trips(verbose=False):
    #cursor.execute("SELECT ID, Sun, Mon, Tues, Wes, Thurs, Fri, Sat FROM Trips WHERE ")
    data = cursor.execute("SELECT * FROM Trips ORDER BY Stop_ID, Route_ID, Time").fetchall()
    i = 0
    while i < (len(data) - 1):
        if data[i][0] == data[i + 1][0] and data[i][1] == data[i + 1][1] and data[i][2] == data[i + 1][2]:
            #merge the entries
            merged_days = [data[i][c] | data[i + 1][c] for c in range(sun_offset, sun_offset + 7)]
            merged_days.append(data[i][3])#variable name no longer applies
            cursor.execute("UPDATE Trips SET Sun = ?, Mon = ?, Tues = ?, Wed = ?, Thurs = ?, Fri = ?, Sat = ? WHERE ID = ?", merged_days)
            if verbose:
                print("Removed duplicate trip with ID " + str(data[i + 1][3]))
            cursor.execute("DELETE FROM Trips WHERE ID=?", [data[i + 1][3]])
        i += 1
    connection.commit()


#import_stops_trips version 2:
#for each file:
    #make sure all of the times are 0 or max
    #create the dictionary
    #fill in blank times
    #iterate for each cycle (eg. 6 times = 6 iterations)
        #for each stop in schedule:
            #add the stop
            #fill in the previous stop's "next" if applicable

# import_stops("../Routes/Friday/Campus Shuttle.json", True)