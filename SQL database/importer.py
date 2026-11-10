#import the json files into the database
from get_data import *
from put_data import *

#make the route name match the one in the database
def get_route_alias(route_name: str) -> str:
    if route_name[-8:] == " Inbound":#remove " Inbound" and " Outbound" from file names to reduce the number of elements in the dictionary
        route_name = route_name[:-8]
    elif route_name[-9:] == " Outbound":
        route_name = route_name[:-9]
    alis_map = {
        "Campus Shuttle" : "Campus Shuttle Outer Loop",
        "Downtown Center–Leroy St" : "Downtown Center Leroy",
        "Downtown Center–Leroy St Late Nite" : "Late Nite Downtown Center Leroy",#en dash
        "ITC–UClub" : "ITC-UClub Shuttle",
        "Oakdale Commons" : "Oakdale Commons Shuttle",
        "UClub" : "UClub Shuttle",
        
        "Vestal Shopping" : "Vestal Shopping Shuttle",
        "Westside Late Nite" : "Late Nite Westside"
    }
    if route_name in alis_map:
        route_name = alis_map[route_name]
    return route_name
    
days = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
for i in range(0, 7):
    files = Path("Routes\\" + days[i]).glob("*.json")
    for file in files:
        route_name = file.stem
        route_name = get_route_alias(route_name)
        route_id = get_route_id(route_name)
        if route_id == None:
            raise RuntimeError("Couldn't find route ID for route " + route_name)
        import_stops_trips(str(file), i, route_id)
        print("Imported " + str(file))
        remove_duplicate_trips(True)
print("Done")