#query data from the database
#import sqlite3
from SQL_injection_guard import *
from database_funcs import *

connection = open_connection()#see database_funcs
cursor = connection.cursor()

#acceptable values for db_name: "Stops", "Routes", "Trips"
def get_database(db_name: str) -> list[tuple]:
    validate_db_name(db_name)
    cursor.execute(f"SELECT * FROM {db_name}")
    return cursor.fetchall()

#return a list.
#each element in the list corresponds to a column.
#For that element, that value corresponds to the longest string in the column.
def get_max_col_length(db_name: str) -> list[int]:
    validate_db_name(db_name)
    cols = get_columns(db_name)
    m_list = list()
    for col in cols:
        cursor.execute(f"SELECT MAX(LENGTH({col})) AS Max_Length_String FROM {db_name}")
        m_list.append(cursor.fetchone()[0])#put values in the list
        if not m_list[-1]:
            m_list[-1] = 0#replace None with 0
    return m_list
# get a list of columns from the "Stops" table

def get_columns(db_name: str) -> list[str]:
    validate_db_name(db_name)
    cols = cursor.execute(f"SELECT name FROM pragma_table_info('{db_name}')")
    cols_l = list()
    for col in cols: #"col" is a list containing only one element. This loop exists to get rid of the extra parenthesis and commas.
        cols_l.append(col[0])
    return cols_l

#return the rows that match a specified value (usually 0-1 rows)
def get_rows(db_name: str, field_name: str, field_value: str) -> list[tuple]:
    validate_db_field_name(db_name, field_name)
    return cursor.execute(f"SELECT * FROM {db_name} WHERE {field_name}=?", [field_value]).fetchall()
#return the number of rows that match a specified value (usually 0-1 rows)
def get_num_rows(db_name: str, field_name: str, field_value: str) -> int:
    validate_db_field_name(db_name, field_name)
    return cursor.execute(f"SELECT COUNT(*) FROM {db_name} WHERE {field_name}=?", [field_value]).fetchone()[0]

#get times for a stop in the specified route
def get_times(stop_id: int, route_id: int) -> list[int]:
    unfiltered = cursor.execute("SELECT Time FROM Trips WHERE Stop_ID=? AND Route_ID=?", [stop_id, route_id]).fetchall()#list of tuples
    return [t[0] for t in unfiltered]#convert from list[tuple] to list[int], since each tuple only has one element and an annoying comma
#get times for a stop across all routes
def get_times_all(stop_id: int) -> list[int]:
    unfiltered = cursor.execute("SELECT Time FROM Trips WHERE Stop_ID=?", [stop_id]).fetchall() #see prev function
    return [t[0] for t in unfiltered]#convert from list[tuple] to list[int], since each tuple only has one element and an annoying comma

#given a route name, get the route ID. Returns None if the route doesn't exist.
def get_route_id(name: str) -> int:
    return cursor.execute("SELECT id FROM Routes WHERE Name=?", [name]).fetchone()[0]
#given a stop name, get the stop ID. Returns None if the stop doesn't exist.
def get_stop_id(name: str) -> int:
    return cursor.execute("SELECT id FROM Stops WHERE Name=?", [name]).fetchone()[0]


#sample queries. Note: if you run these from this file, they will execute twice.
#===========================
# print(get_database("Stops"))
# print_list_of_tuples_on_separate_lines(get_database("Stops"))
# print(type(get_database("Stops")))
# print(get_max_col_length("Stops"))
# print(get_columns("stOps"))
# r1 =get_rows("stops", "Name", "*")
# print(r1)
# r2 = get_rows("stops", "Name", "Mohawk")
# print(r2)
# print(type(get_columns("Stops")))
#get_rows("stops", "Name", "Mohawk")
#get_route_id("Vestal Shopping Shuttle")