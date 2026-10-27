#put data into the databse
import sqlite3
import json
from pathlib import Path
from utils import *
from SQL_injection_guard import *

if not (Path("main.db").exists()):
    raise FileNotFoundError#prevent the program from creating a new empty main.db file if it doesn't exist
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


#import_stops("../Routes/Friday/Campus Shuttle.json")
cursor.execute("SELECT * FROM stops WHERE Name='Mohawk';")
d = cursor.fetchall()
cursor.execute("SELECT * FROM stops WHERE Name='Mohwk';")
e = cursor.fetchall()
# d = list(cursor.execute("SELECT * FROM stops WHERE Name='Mohawk';"))
# e = list(cursor.execute("SELECT * FROM stops WHERE Name='Mohwk';"))
print(d)
print(e)