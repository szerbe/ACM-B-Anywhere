import time
from time import struct_time
TIME_FORMAT = "%I:%M %p"
#converts the string representation of the time (as used in the SQL database and json files) into a struct_time
def str_to_time(input: str) -> struct_time:
    return time.strptime(input, TIME_FORMAT)

#converts a struct_time into the string representation of the time (as used in the SQL databse and json files)
def time_to_str(input: struct_time) -> str:
    time_str = time.strftime(TIME_FORMAT, input)
    if time_str[0] == '0':#remove leading 0 if applicable
        time_str = time_str[1:]
    return time_str
#return the difference (in seconds) between the two times. Times between #TODO find cutoff time
def time_diff(start: struct_time, end: struct_time):
    return               

for x in ["1:04 PM", "1:04 am", "12:00 am", "12:01 pM"]:
    struct_time_ = str_to_time(x)
    str_ = time_to_str(struct_time_)
    print(str_)