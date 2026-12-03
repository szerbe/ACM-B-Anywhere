import sys
import sqlite3
from pathlib import Path
from get_data import *
from time_converter import *
def open_connection() -> sqlite3.Connection:
    db_path = sys.path[0] + "\\main.db"#the database path, as a string

    if not (Path(db_path).exists()):
        raise FileNotFoundError("Database not found.")#prevent the program from creating a new empty main.db file if it doesn't exist
    return sqlite3.connect(db_path)



#given a dictionary of stops and times, fill in the blank entries by estimating the distance
#Only works if each stop is either completely filled with times or completely empty. If this is not the case, the function raises an error.
def fill_in_blank_times(schedule: dict[str, list[str]]):
    #For naming purposes, imagine the data is stored like an array (it's not actually stored like an array - this is only for abstraction purposes)
    #one row represents all of the times that the bus will visit a particular stop
    #one column represents the times for one round/one-way trip of the bus
    #-----start of data validation procedure-----
    length_set = set()#contains the length of each row
    time_list: list[str]
    for time_list in schedule.values():
        length_set.add(len(time_list))
    length_set.discard(0)
    match len(length_set):
        case 0:#at this point, all stops have no times (each row is empty)
            raise Exception("Cannot infer times form a schedule with no times to infer from")
        case 1:#at this point, each stop with >0 times has the same number of times (each non-empty row is the same length)
            pass
        case 2:#at this point, each stop in the schedule either has no times or all times, except for the first entry, which has double times.
            #(each non-empty row can only be one of two lengths)
            #ensure that the longer of the two lengths is in the first row
            length_list = list(length_set)
            length_list.sort()
            is_first = True#is this the first row?
            for times in schedule.values():
                if is_first:
                    if (len(times) != length_list[1]):#verify that the first row is the longest
                        raise ValueError("Cannot parse schedule (times must be either completely filled in or completely empty).\nDebug: " + str(length_set))
                    is_first = False
                elif (len(times)) and (len(times) != length_list[0]):#verify that this row is not the longest
                    raise ValueError("Cannot parse schedule (times must be either completely filled in or completely empty).\nDebug: " + str(length_set))
                
                
            #move half the items in first_stop_list to last_stop_list
            first_stop_list = next(iter(schedule.values()))#get the first row
            first_stop_list_new = []
            last_stop_list = []
            while len(first_stop_list):
                first_stop_list_new.append(first_stop_list.pop(0))
                last_stop_list.append(first_stop_list.pop(0))
            schedule["FIRST_STOP"] = last_stop_list
            schedule[next(iter(schedule.keys()))] = first_stop_list_new
        case _:#at this point, each stop with >0 times can have many different numbers of times
            #(each non-zero row can have 3+ different possible lengths)
            raise Exception("Cannot parse schedule (times must be either completely filled in or completely empty)\nDebug: " + str(length_set))
    num_times = min(length_set)#the number of times for each stop (the number of columns)
    
    #-----end of data validation procedure-----
    
    #start filling in the blank times now
    last_filled_stop_r = 0#index of the last stop with filled times (index within `stops`) (index of the latest non-empty row)
    
    stops: list[tuple[str, list[str]]] = list(schedule.items())#convert so that rows can be indexed
    
    #from_ and to are rows (both inclusive)
    #fill all columns of times between the two rows
    def do_the_filling(from_: int, to: int):
        #-----calculate the euclidean distance between each stop and the total distance-----
        if (to - from_ < 2) and (to != 0):
            raise ValueError("The range [from_, to] must be at least 3")
        distances: list[float] = []#distances between stops (rows)
        total_distance = 0
        
        for row_ind in range(from_, to):#si = row #
            #iteration excludes `to`
            coord_a: tuple[float, float] = get_stop_coords_n(stops[row_ind][0])
            coord_b: tuple[float, float] = get_stop_coords_n(stops[row_ind+1][0])
            distance = calculate_distance(coord_a[0], coord_a[1], coord_b[0], coord_b[1])#distance to the next stop (from row_ind to row_ind+1)
            distances.append(distance)
            total_distance += distance
        #---end of distance calculation-----
        for col_i in range(num_times):#col_i = col #
            #normalize distance based on total_distance and time_difference for this column
            start_time: struct_time = str_to_time(stops[from_][1][col_i])
            end_time: struct_time = str_to_time(stops[to][1][col_i])
            time_diff_secs: int = time_diff(start_time, end_time)
            spkm: float =  time_diff_secs / total_distance #average seconds per km that the bus travels
            
            #compute pickup time for the cells and put it into the list
            curr_time = start_time#be careful of overriding start_time if you decide to update this function
            for row_i in range(from_ + 1, to):
                distances_iterator = iter(distances)
                delta_s: float = next(distances_iterator) * spkm#how long it takes to go from the previous stop to this stop
                curr_time: struct_time = add_secs(curr_time, delta_s)
                stops[row_i][1][col_i] = time_to_str(curr_time)
        
    #i is a row
    for i in range(len(stops)):
        times: list[str] = stops[i][1]
        if i == 0:#data validation: make sure the first row isn't empty
            if len(times) == 0:
                raise Exception("Cannot parse schedule (times must be either completely filled in or completely empty)\nDebug: " + str(times))
        elif len(times) != 0:#if this row is not empty
            if ((i - 1) != (last_filled_stop_r)):#if the last filled row was not the previous row
                do_the_filling(last_filled_stop_r, i)
            last_filled_stop_r = i
            #TODO finish function (after todo on line 71)
    print(schedule)
            
#copy and pasted from API/route_api/services/location.py because I can't figure out how to run a python script from a parent directory
#last updated 11/28/2026   
import math 
def calculate_distance(lat1: float, long1: float, lat2: float, long2: float) -> float:
    """Calculates the distance in kilometers between two GPS coordinates on Earth."""
    R = 6371.0  # Radius of Earth in km
    dlat = math.radians(lat2 - lat1)
    dlong = math.radians(long2 - long1)
    a = (math.sin(dlat / 2) ** 2 +
         math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlong / 2) ** 2)
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c
