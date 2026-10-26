#query data from the database
import sqlite3
import json
from utils import *

connection = sqlite3.connect("main.db")
cursor = connection.cursor()

# open_json("../Routes/Friday/Campus Shuttle.json")