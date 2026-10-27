#query data from the database
import sqlite3
import json
from pathlib import Path
from SQL_injection_guard import *

if not (Path("main.db").exists()):
    raise FileNotFoundError#prevent the program from creating a new empty main.db file if it doesn't exist
connection = sqlite3.connect("main.db")
cursor = connection.cursor()

#acceptable values for db_name: "Stops", "Routes", "Trips"
def get_database(db_name: str) -> list[tuple]:
    validate_db_name(db_name)
    cursor.execute("SELECT * FROM "+ db_name)
    return cursor.fetchall()
#return a list.
#each element in the list corresponds to a column.
#For that element, that value corresponds to the longest string in the column.
def get_max_col_length(db_name: str) -> list[int]:
    validate_db_name(db_name)
    cols = get_columns(db_name)
    m_list = list()
    for col in cols:
        cursor.execute("SELECT MAX(LENGTH(" + col + ")) AS Max_Length_String FROM " + db_name)
        m_list.append(cursor.fetchone()[0])#put values in the list
        if not m_list[-1]:
            m_list[-1] = 0#replace None with 0
    return m_list
# get a list of columns from the "Stops" table
def get_columns(db_name: str) -> list[str]:
    validate_db_name(db_name)
    cols = cursor.execute("SELECT name FROM pragma_table_info('" + db_name + "')")
    cols_l = list()
    for col in cols: #"col" is a list containing only one element. This loop exists to get rid of the extra parenthesis and commas.
        cols_l.append(col[0])
    return cols_l
#todo fix sql injection vulnerability
def get_rows(db_name: str, field_name: str, field_value: str) -> list:
    validate_db_field_name(db_name, field_name)
    cursor.execute("SELECT * FROM " + db_name + " WHERE " + field_name + "=" + field_value)


#print(get_database("Stops"))
# print_list_of_tuples_on_separate_lines(get_database("Stops"))
# print(type(get_database("Stops")))
# print(get_max_col_length("Stops"))
print(get_columns("stOps"))
# print(type(get_columns("Stops")))