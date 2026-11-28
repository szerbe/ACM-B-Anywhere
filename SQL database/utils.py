#import statements at the bottom
sun_offset = 4 #the number of columns before Sun in the Trips table
def json_to_dict(file_name: str, path_is_relative_to_script=False) -> dict: 
    if path_is_relative_to_script:
        #This attribution is for the parsing the file path, NOT for the whole function
        # Source - https://stackoverflow.com/a/918178
        # Posted by Jason Baker, modified by community.
        # Retrieved 2026-10-27, License - CC BY-SA 4.0
        import os
        dirname = os.path.dirname(__file__)
        file_name = os.path.join(dirname, file_name)
    with open(file_name) as json_file:
        data = json.load(json_file)
        #print(type(data))
        return data
def print_list_of_tuples_on_separate_lines(l: list[tuple]) -> None:
    for tup in l:
        print(tup)
def print_if_true(s: str, c: bool) -> None:
    if c:
        print(s)
def assertions_enabled() -> bool:
    try:
        assert(0)
    except AssertionError:
        return True
    return False
#given an int representation of the day (0-6), return the corresponding day string (eg. get_day_str(5) returns "Fri")
#these strings correspond to the column headers in the Trips SQL database
def get_day_str(day_i: int) -> str:
    days = ["Sun", "Mon", "Tues", "Wed", "Thurs", "Fri", "Sat"]
    if assertions_enabled():
        cols = get_columns("Trips")
        for i in range(7):
            # print(days[i])
            # print(cols[i + sun_offset])
            assert(days[i] == cols[i + sun_offset])
    return days[day_i]
#convert a list of tuples to a list, taking only the first element of each tuple and throwing out the rest
def filter_list_of_tuples(input: list[tuple]) -> list:
    return [t[0] for t in input]


import json
from get_data import get_columns