#put data into the databse
import sqlite3
import json
from pathlib import Path
from utils import *
from SQL_injection_guard import *
from get_data import get_num_rows
from database_funcs import *


connection = open_connection()
cursor = connection.cursor()

#import ONLY the bus stops. Assumes the stops are all in a list in the key "Schedule"
def import_stops(path_to_json: str, verbose=False) -> None:
    dic = json_to_dict(path_to_json)
    stops = dic["Schedule"]
    for stop in stops:
        stop_l = [stop]
        if (get_num_rows("Stops", "Name", stop)):
            cursor.execute("INSERT INTO stops (Name) VALUES (?)", stop_l)
            print("Added " + stop)
        else:
            print(stop + " already exists")
    connection.commit()


import_stops("../Routes/Friday/Campus Shuttle.json")