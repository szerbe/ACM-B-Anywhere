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
    for stop_name, times in stops.items():
        #create stop if necessary
        if not get_num_rows("Stops", "Name", stop_name):#if the stop does not exist in the database, create it
            cursor.execute("INSERT INTO stops (Name) VALUES (?)", [stop_name])#Put the stop into a list (with 1 element) before inserting it
        stop_id = get_stop_id(stop_name)
        #create/update trip if necessary

        #If there are times for the new trip, iterate:
            #if there are no times for the route for any day:
                #add the trip for this day
            #elif ∃ a no-time entry
                #set the current day in the old entry to 0
                #if there are no other days
                    #replace the entry and make sure to set the current day back to 1
                #else (there are other days)
                    #add the entry
            #else (∃ a timed entry)
                #add the new entry
        #else (new entry has no times)
            #if there are no times for the route for any day:
                #add the trip for this day
            #elif ∃ a no-time entry
                #include this day in the no-time entry
            #else (∃ a timed entry)
                #do nothing
'''
        #If there are times for the new trip, iterate:
        if times:
            times_old = get_times(stop_id, route_id)
            #if there are no times for the existing trip for any day:
            if 
                #add the trip for this day
            #elif ∃ a no-time entry
                #set the current day in the old entry to 0
                #if there are no other days
                    #replace the entry and make sure to set the current day back to 1
                #else (there are other days)
                    #add the entry
            #else (∃ a timed entry)
                #add the new entry
        #else (new entry has no times)
        else:
            #if there are no times for the route for any day:
                #add the trip for this day
            #elif ∃ a no-time entry
                #include this day in the no-time entry
            #else (∃ a timed entry)
                #do nothing
'''

import_stops("../Routes/Friday/Campus Shuttle.json", True)