#put data into the databse
import sqlite3
import json
from utils import *

connection = sqlite3.connect("main.db")
cursor = connection.cursor()
