#put data into the databse
import sqlite3
import json
from utils import *
from database_funcs import *

connection = sqlite3.connect("main.db")
cursor = connection.cursor()

#import ONLY the bus stops. Assumes the stops are all in a list in the key "Schedule"
#vulnerable to SQL injection
def import_stops(path_to_json: str):
    raise Exception("Unfinished")
    dic = json_to_dict(path_to_json)
    stops = dic["Schedule"]
    for stop in stops:
        stop_l = [stop]
        print(stop)
        cursor.execute("INSERT INTO stops (Name) VALUES (?)", stop_l)
    connection.commit()


import_stops("../Routes/Friday/Campus Shuttle.json")