import time
from time import struct_time
TIME_FORMAT = "%I:%M %p"
#if the input is below 4, add 24 and return the result. Otherwise, return the input.
def add_24_if_below_4(num: int) -> int:
    if num < 4:
        num += 24
    return num
#converts the string representation of the time (as used in the SQL database and json files) into a struct_time
def str_to_time(input: str) -> struct_time:
    return time.strptime(input, TIME_FORMAT)

#converts a struct_time into the string representation of the time (as used in the SQL databse and json files)
def time_to_str(input: struct_time) -> str:
    time_str = time.strftime(TIME_FORMAT, input)
    if time_str[0] == '0':#remove leading 0 if applicable
        time_str = time_str[1:]
    return time_str
#return the difference (in seconds) between the two times. Times between #12:00 am and 3:59 am are assumed to be on the next day.
def time_diff(start: struct_time, end: struct_time) -> int:
    start_hr = add_24_if_below_4(start.tm_hour)
    end_hr = add_24_if_below_4(end.tm_hour)
    hr_diff = end_hr - start_hr
    min_diff = end.tm_min - start.tm_min
    sec_diff = end.tm_sec - start.tm_sec
    return (hr_diff * 60 * 60) + (min_diff * 60) + sec_diff

#add a certain number of seconds to in_time and reutrns the result. in_time remains unchanged.
#Raises an overflow error if it subtracts below 4:00:00 AM or above 3:59:59 AM
def add_secs(in_time: struct_time, num_secs: int | float) -> struct_time:
    in_hr = add_24_if_below_4(in_time.tm_hour)
    total_secs = in_hr*60*60 + in_time.tm_min*60 + in_time.tm_sec
    total_secs += num_secs
    if (total_secs < (60*60*4)):
        raise OverflowError()
    elif (total_secs >= (60*60*28)):
        raise OverflowError()
    out_hr = (total_secs // 3600) % 24
    out_min = (total_secs % 3600) // 60
    out_sec = total_secs % 60
    return time.gmtime(total_secs)