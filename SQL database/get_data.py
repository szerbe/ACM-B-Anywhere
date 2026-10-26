import sqlite3
import json
import ACM-fall-26-team-1 import foo#i don't know how to let files interact

connection = sqlite3.connect("main.db")
cursor = connection.cursor()
# def json_to_dict(file_name: str) -> dict: 
#     with open(file_name) as json_file:
#         data = json.load(json_file)
#         #print(type(data))
#         return data

# open_json("../Routes/Friday/Campus Shuttle.json")