import json
from pathlib import Path

parentDir = Path(__file__).resolve().parent.parent
daysOfWeek = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

# Returns a list of all the stops in the database
def getAllStops():
    stopData = []
    for day in daysOfWeek:
        for file in Path(str(parentDir)+"/Routes/"+day).iterdir():
            with open(file) as f:
                route = json.load(f)
                for stop in route["Schedule"]:
                    if stop not in stopData:
                        stopData.append(stop)
    return stopData


# Gets all the stops in the database and adds latitude and longitude using google maps api
def main():
    print(getAllStops())

main()