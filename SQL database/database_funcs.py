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
    #find which entries need replacing
    length_set = set()
    time_list: list[str]
    for time_list in schedule.values():
        length_set.add(len(time_list))
    length_set.discard(0)
    match len(length_set):
        case 0:#at this point, all stops have no times
            raise Exception("Cannot infer times form a schedule with no times to infer from")
        case 1:#at this point, each stop with >0 times has the same number of times
            pass
        case 2:#at this point, each stop in the schedule either has no times or all times, except for the first entry, which has double times.
            #data validation
            length_list = list(length_set)
            length_list.sort()
            is_first = True#is this the first entry in the dictionary?
            for times in schedule.values():
                if is_first:
                    if (len(times) != length_list[1]):#verify that the first stop has the most times
                        raise ValueError("Cannot parse schedule (times must be either completely filled in or completely empty).\nDebug: " + str(length_set))
                    is_first = False
                elif (len(times)) and (len(times) != length_list[0]):#verify that this stop does not have the most times
                    raise ValueError("Cannot parse schedule (times must be either completely filled in or completely empty).\nDebug: " + str(length_set))
                
                
            #move half the items in first_stop_list to last_stop_list
            first_stop_list = next(iter(schedule.values()))#a list of the times for the first stop
            first_stop_list_len = len(first_stop_list)
            last_stop_list = []
            for i in range(1, first_stop_list_len // 2):#only goes to half the length because the size of the list gets cut in half at the end
                last_stop_list.append(first_stop_list.pop(i))
            schedule["FIRST_STOP"] = last_stop_list
            schedule[next(iter(schedule.keys()))] = first_stop_list
        case _:#at this point, each stop with >0 times can have many different numbers of times
            raise Exception("Cannot parse schedule (times must be either completely filled in or completely empty)\nDebug: " + str(length_set))
    num_times = min(length_set)#the number of times for each stop
    
    #start filling in the blank times now
    last_filled_stop = 0#index of the last stop with filled times (index within `stops`)
    
    stops: list[tuple[str, list[str]]] = list(schedule.items())
    
    #from_ and to are indicies of stops (both inclusive)
    #a `to` value of 0 indicates that this will try to fill the rest of the schedule (until the end)
    def do_the_filling(from_: int, to: int):
        
        if (to - from_ < 2) and (to != 0):
            raise ValueError("To must be after from (or 0)")
        distances: list[float] = []#distances between stops
        total_distance = 0
        #regex that matches the time. Looks for:
        #1-2 digits at the beginning of the string (group 1), followed by
        #a colon, followed by
        #2 digits (group 2), followed by
        #0 or more spaces, followed by
        #the character 'a' or 'p' (group 3), followed by
        #the character 'm' (group 3)
        #re.I makes it ignore the case
        #see https://regex101.com/ for regex help
        #time_regex = re.compile(r"\A(\d{1,2}):(\d{2}) *([ap]m)", re.I)
        
        for si in range(from_, to):#si = stop index
            coord_a: tuple[float, float] = get_stop_coords_n(stops[si][0])
            coord_b: tuple[float, float] = get_stop_coords_n(stops[si+1][0])
            distance = calculate_distance(coord_a[0], coord_a[1], coord_b[0], coord_b[1])
            distances.append(distance)
            total_distance += distance
            #normalize distance based on total_distance and time difference. This process is different for each time, so it iterates for all of the times. (the inner indicies in stops)
            for ti in range(num_times):#ti = time index
                start_time: struct_time = str_to_time(stops[from_][1][ti])
                end_time: struct_time = str_to_time(stops[to][1][ti])
                time_diff_secs: int = time_diff(start_time, end_time)
                kmps: float = total_distance / time_diff_secs#average km per second that the bus travels
                #TODO pick up here (compute time per stop based on distance)
            
            #TODO add support for filling in the end
        
    for i in range(len(stops)):
        times: list[str] = stops[i][1]
        if i == 0:#data validation
            if len(times) == 0:
                raise Exception("Cannot parse schedule (times must be either completely filled in or completely empty)\nDebug: " + str(times))
        elif len(times) != 0:#full stop
            if ((i - 1) != (last_filled_stop)):#if the last filled stop was not the previous stop
                do_the_filling(last_filled_stop, i)
            last_filled_stop = i
            #TODO finish function (after todo on line 71)
            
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
